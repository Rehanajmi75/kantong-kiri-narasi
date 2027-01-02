"""Membaca statistik post TikTok dan Instagram yang sudah tayang, dari Buffer. Hanya membaca, tidak mengubah apa pun di sana.

    python dashboard/angka-buffer.py coba [--gembok <berkas>]   # jenis angka yang ada; isi lengkapnya hanya ke <berkas>
    python dashboard/angka-buffer.py catat                      # menambah views, like, komentar ke dashboard/bacaan-buffer.jsonl

Repo dan log GitHub ini publik. Yang dicatat hanya views, like, dan komentar, yang memang terlihat siapa saja di TikTok dan
Instagram. Angka yang tidak terlihat umum (lama tonton, jangkauan, disimpan) hanya ditulis ke <berkas>, yang dikunci workflow
sebelum keluar dari runner. Buffer memperbarui angkanya sekali sehari, sampai 30 hari sesudah tayang.
"""
import argparse
import importlib.util
import json
import os
import re
from collections import Counter
from datetime import datetime

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_spek = importlib.util.spec_from_file_location("tiktok_buffer", os.path.join(AKAR, "tiktok", "tiktok-buffer.py"))
tb = importlib.util.module_from_spec(_spek)
_spek.loader.exec_module(tb)
CATATAN = os.path.join(AKAR, "dashboard", "bacaan-buffer.jsonl")
AKUN = {"tiktok": "kantongceritaid", "instagram": "kantongkiriid", "facebook": "kantong cerita"}
KUERI = ("query($o: OrganizationId!, $c: [ChannelId!], $a: String) { posts(first: 50, after: $a, input: {organizationId: $o, "
         "filter: {channelIds: $c, status: [sent]}}) { edges { node { id text dueAt sentAt externalLink metricsUpdatedAt "
         "metrics { type name value unit description } } } pageInfo { hasNextPage endCursor } } }")


def baca():
    """{platform: [post yang sudah tayang, dengan angkanya]}"""
    hasil = {}
    for o in tb.gql("query { account { organizations { id } } }")["account"]["organizations"]:
        tb.sembunyikan(o["id"])
        for c in tb.gql("query($o: OrganizationId!) { channels(input: {organizationId: $o}) { id name displayName service } }",
                        {"o": o["id"]})["channels"]:
            nama = {str(c[k] or "").lstrip("@").lower() for k in ("name", "displayName")}
            if AKUN.get(c["service"]) not in nama:
                continue
            post, setelah = [], None
            while True:
                d = tb.gql(KUERI, {"o": o["id"], "c": [c["id"]], "a": setelah})["posts"]
                post += [e["node"] for e in d["edges"] or []]
                if not d["pageInfo"]["hasNextPage"]:
                    break
                setelah = d["pageInfo"]["endCursor"]
            hasil[c["service"]] = post
    return hasil


def ada(p):
    """Angkanya sudah terbaca sesudah post itu tayang. Nol views berarti platform belum mengirim angkanya."""
    return bool(p["metricsUpdatedAt"] and p["sentAt"] and p["metricsUpdatedAt"] > p["sentAt"]
                and any(m["type"] == "views" and m["value"] for m in p["metrics"] or []))


def catat(hasil):
    """Satu baris per platform per bacaan baru. Kunci post: nomor video TikTok atau kode Reel di link-nya."""
    lama = {}
    if os.path.exists(CATATAN):
        with open(CATATAN, encoding="utf-8") as f:
            for b in map(json.loads, filter(str.strip, f)):
                lama[b["platform"]] = b["post"]
    for p, post in hasil.items():
        baru = {}
        for x in filter(ada, post):
            kode = re.search(r"/(?:video|reel)/([\w-]+)", x["externalLink"] or "")
            if kode:
                m = {a["type"]: int(a["value"] or 0) for a in x["metrics"]}
                baru[kode[1]] = {"views": m["views"], "likes": m.get("reactions"), "komentar": m.get("comments"),
                                 "dibaca": x["metricsUpdatedAt"][:16] + "Z"}
        if not baru or baru == lama.get(p):
            print(f"{p}: tidak ada angka baru")
            continue
        with open(CATATAN, "a", encoding="utf-8") as f:
            f.write(json.dumps({"waktu": datetime.now(tb.yt.zona()).isoformat(timespec="seconds"), "platform": p, "post": baru},
                               ensure_ascii=False) + "\n")
        print(f"{p}: dicatat {len(baru)} dari {len(post)} post")


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("aksi", choices=["coba", "catat"])
    a.add_argument("--gembok", default="")
    a = a.parse_args()
    try:
        hasil = baca()
    except tb.yt.Gagal as e:
        tb.yt.berhenti(str(e))
    if a.aksi == "catat":
        catat(hasil)
        return
    for j in tb.gql('{ __schema { types { name fields { name } } } }')["__schema"]["types"]:  # nama isian saja, tanpa nilainya
        cocok = [f["name"] for f in j["fields"] or [] if re.search("follow|fan|audience|subscri", f["name"], re.I)]
        if cocok or j["name"].startswith("Facebook"):
            print(f"{j['name']}: {', '.join(cocok or [f['name'] for f in j['fields'] or []])}")
    for p, post in hasil.items():
        isi = Counter(f"{m['type']} ({m['unit']})" for x in post for m in x["metrics"] or [] if m["value"])
        print(f"{p}: {len(post)} post tayang, {sum(bool(x['metrics']) for x in post)} punya angka")
        for jenis, n in sorted(isi.items()):
            print(f"  {jenis}: terisi di {n} post")
    if a.gembok:
        with open(a.gembok, "w", encoding="utf-8") as f:
            json.dump(hasil, f, ensure_ascii=False)


if __name__ == "__main__":
    main()
