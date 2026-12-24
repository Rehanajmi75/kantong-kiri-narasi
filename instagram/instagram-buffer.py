"""Kirim Reels Kantong ke Instagram lewat API Buffer. Memakai fungsi bersama dari tiktok/tiktok-buffer.py."""
import argparse
import importlib.util
import os
import sys

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_s = importlib.util.spec_from_file_location("tb", os.path.join(AKAR, "tiktok", "tiktok-buffer.py"))
tb = importlib.util.module_from_spec(_s)
_s.loader.exec_module(tb)
yt = tb.yt


def cek_akun():
    orgs = tb.gql("query { account { organizations { id name limits { channels scheduledPosts } } } }")["account"]["organizations"]
    for o in orgs:
        tb.sembunyikan(o["id"])
        kolom = tb.pilihan("Channel", 2)
        for c in tb.gql("query($o: OrganizationId!) { channels(input: {organizationId: $o}) { id name displayName service "
                        "type isDisconnected isLocked isQueuePaused externalLink } }", {"o": o["id"]})["channels"]:
            print({k: v for k, v in c.items() if k != "id"}, o["limits"])
            if c["service"] == "instagram":
                try:
                    d = tb.gql("query($i: ChannelId!) { channel(input: {id: $i}) { metadata { __typename ... on InstagramMetadata { defaultToReminders } } } }", {"i": c["id"]})
                    print(d)
                except yt.Gagal as e:
                    print("metadata:", e)
                for p in tb.post_di_buffer(o["id"], c["id"]):
                    print(p["status"], p["dueAt"], p["externalLink"], repr(p["text"][:80]))
    for t in ("CreatePostInput", "PostInputMetaData", "InstagramPostMetadataInput", "AssetInput", "VideoAssetInput",
              "VideoAssetMetadataInput", "VideoMetadataInput"):
        d = tb.gql("query($n: String!) { __type(name: $n) { inputFields { name description type { kind name ofType { kind name ofType { kind name ofType { name } } } } } } }", {"n": t})["__type"]
        print("==", t, "tidak ada" if not d else "")
        for f in (d or {}).get("inputFields") or []:
            print("  ", f["name"], f["type"], "-", (f["description"] or "")[:200])
    d = tb.gql('{ __type(name: "PostType") { enumValues { name } } }')["__type"]
    print("PostType", [e["name"] for e in (d or {}).get("enumValues") or []])


def main():
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument("aksi", choices=["cek-akun"])
    a.add_argument("nama", nargs="?", default="")
    a.add_argument("--jadwal", default="")
    a.add_argument("--kode", default="")
    a = a.parse_args()
    try:
        cek_akun()
    except yt.Gagal as e:
        yt.berhenti(str(e))


if __name__ == "__main__":
    main()
