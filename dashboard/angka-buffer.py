"""Membaca statistik post TikTok dan Instagram yang sudah tayang, dari Buffer. Hanya membaca, tidak mengubah apa pun di sana.

    python dashboard/angka-buffer.py coba [--gembok <berkas>]   # jenis angka yang ada; isi lengkapnya hanya ke <berkas>

Repo dan log GitHub ini publik. Yang boleh dicetak hanya jenis angka dan jumlah postnya. Angka yang tidak terlihat umum
(lama tonton, jangkauan, disimpan) hanya ditulis ke <berkas>, yang dikunci workflow sebelum keluar dari runner.
"""
import argparse
import importlib.util
import json
import os
from collections import Counter

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_spek = importlib.util.spec_from_file_location("tiktok_buffer", os.path.join(AKAR, "tiktok", "tiktok-buffer.py"))
tb = importlib.util.module_from_spec(_spek)
_spek.loader.exec_module(tb)
AKUN = {"tiktok": "kantongceritaid", "instagram": "kantongkiriid"}
KUERI = ("query($o: OrganizationId!, $c: [ChannelId!], $a: String) { posts(first: 50, after: $a, input: {organizationId: $o, "
         "filter: {channelIds: $c, status: [sent]}}) { edges { node { id text dueAt sentAt externalLink metricsUpdatedAt "
         "metrics { type name value unit } } } pageInfo { hasNextPage endCursor } } }")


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


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("aksi", choices=["coba"])
    a.add_argument("--gembok", default="")
    a = a.parse_args()
    try:
        hasil = baca()
    except tb.yt.Gagal as e:
        tb.yt.berhenti(str(e))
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
