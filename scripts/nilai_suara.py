"""Nilai kualitas suara narasi (gratis), dibandingkan dengan suara asli Raihan (voice/ref-re-v1.wav).

    python scripts/nilai_suara.py audio-draf/short-16-gratis/short-16-kopi-susu-setahun.mp3 ...

Ukuran per berkas (Praat lewat parselmouth):
  hnr_db       harmonis vs desah/serak. Makin rendah makin serak/berdesah.
  jitter_pct   goyang nada antar getaran. Tinggi = suara bergetar/kasar.
  shimmer_pct  goyang keras-pelan antar getaran. Tinggi = serak.
  f0_sd_st     variasi nada (semitone). Rendah = datar/robot.
  kata_per_mnt kecepatan bicara (kata naskah / durasi bicara).
  klip_pct     sampel yang mentok (distorsi).
  lantai_db    derau di jeda (makin rendah makin bersih).
  jeda_panjang jumlah jeda di atas 0,9 detik.

Vonis: "lolos", "ragu" (kirim potongan ke Raihan untuk didengar) atau "gagal" (buat ulang, lalu
ElevenLabs kalau tetap gagal). Batas dibandingkan dengan suara referensi supaya adil untuk suara Raihan.
Hasil: <berkas>.suara.json di sebelah MP3, plus tabel di log.
"""
import json
import os
import subprocess
import sys
import tempfile

import numpy as np
import parselmouth
from parselmouth.praat import call

REF = "voice/ref-re-v1.wav"


def ke_wav(path):
    fd, out = tempfile.mkstemp(suffix=".wav")
    os.close(fd)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", path, "-ac", "1", "-ar", "22050", out], check=True)
    return out


def jumlah_kata(path):
    stem = os.path.splitext(os.path.basename(path))[0].split("__")[0]
    for cand in (f"naskah/{stem}.txt", os.path.splitext(path)[0] + ".txt"):
        if os.path.exists(cand):
            return len(open(cand, encoding="utf-8").read().split())
    return None


def ukur(path):
    wav = ke_wav(path)
    try:
        snd = parselmouth.Sound(wav)
    finally:
        os.remove(wav)
    x = snd.values[0]
    dur = snd.get_total_duration()

    pitch = snd.to_pitch_ac(time_step=0.01, pitch_floor=70, pitch_ceiling=400)
    f0 = pitch.selected_array["frequency"]
    f0 = f0[f0 > 0]
    f0_sd_st = float(np.std(12 * np.log2(f0 / np.median(f0)))) if len(f0) > 10 else 0.0

    harm = snd.to_harmonicity_cc(time_step=0.01, minimum_pitch=70)
    hv = harm.values[0]
    hnr = float(np.mean(hv[hv > -100])) if np.any(hv > -100) else 0.0

    pp = call(snd, "To PointProcess (periodic, cc)", 70, 400)
    jitter = call(pp, "Get jitter (local)", 0, 0, 0.0001, 0.02, 1.3) * 100
    shimmer = call([snd, pp], "Get shimmer (local)", 0, 0, 0.0001, 0.02, 1.3, 1.6) * 100

    # energi per 20 ms untuk jeda, derau dan durasi bicara
    n = int(0.02 * snd.sampling_frequency)
    frames = len(x) // n
    rms = np.sqrt(np.mean(x[: frames * n].reshape(frames, n) ** 2, axis=1) + 1e-12)
    db = 20 * np.log10(rms + 1e-12)
    puncak = np.percentile(db, 95)
    diam = db < puncak - 35
    lantai = float(np.percentile(db, 10) - puncak)
    jeda, run = 0, 0
    for d in diam:
        run = run + 1 if d else 0
        if run == 45:  # 0,9 detik
            jeda += 1
    bicara = float((~diam).sum() * 0.02)
    kata = jumlah_kata(path)
    kpm = round(kata / bicara * 60, 1) if kata and bicara > 0 else None
    klip = float(np.mean(np.abs(x) > 0.99) * 100)

    return {
        "durasi": round(dur, 2),
        "hnr_db": round(hnr, 2),
        "jitter_pct": round(jitter, 2),
        "shimmer_pct": round(shimmer, 2),
        "f0_median": round(float(np.median(f0)), 1) if len(f0) else 0,
        "f0_sd_st": round(f0_sd_st, 2),
        "kata_per_mnt": kpm,
        "klip_pct": round(klip, 3),
        "lantai_db": round(lantai, 1),
        "jeda_panjang": jeda,
    }


def vonis(m, ref):
    gagal, ragu = [], []

    def cek(nama, buruk, batas_gagal, batas_ragu, ket):
        if buruk(batas_gagal):
            gagal.append(ket)
        elif buruk(batas_ragu):
            ragu.append(ket)

    cek("hnr", lambda b: m["hnr_db"] < ref["hnr_db"] - b, 5, 3, f"serak/berdesah (HNR {m['hnr_db']} vs asli {ref['hnr_db']} dB)")
    cek("jitter", lambda b: m["jitter_pct"] > ref["jitter_pct"] * b, 2.0, 1.5, f"nada bergetar (jitter {m['jitter_pct']}% vs asli {ref['jitter_pct']}%)")
    cek("shimmer", lambda b: m["shimmer_pct"] > ref["shimmer_pct"] * b, 1.8, 1.4, f"serak (shimmer {m['shimmer_pct']}% vs asli {ref['shimmer_pct']}%)")
    cek("datar", lambda b: m["f0_sd_st"] < ref["f0_sd_st"] * b, 0.5, 0.7, f"datar seperti robot (variasi nada {m['f0_sd_st']} vs asli {ref['f0_sd_st']} st)")
    if m["klip_pct"] > 0.1:
        gagal.append(f"distorsi/klip {m['klip_pct']}%")
    if m["lantai_db"] > -35:
        ragu.append(f"derau di jeda ({m['lantai_db']} dB)")
    if m["kata_per_mnt"]:
        if m["kata_per_mnt"] < 130:
            gagal.append(f"terlalu lambat ({m['kata_per_mnt']} kata/menit)")
        elif m["kata_per_mnt"] < 150:
            ragu.append(f"agak lambat ({m['kata_per_mnt']} kata/menit)")
    if m["jeda_panjang"] > 2:
        ragu.append(f"{m['jeda_panjang']} jeda panjang")
    return ("gagal" if gagal else "ragu" if ragu else "lolos"), gagal + ragu


def main():
    files = [f for f in sys.argv[1:] if f.strip()]
    ref = ukur(REF)
    print("REFERENSI", REF, json.dumps(ref))
    hasil = {}
    for f in files:
        m = ukur(f)
        v, alasan = vonis(m, ref)
        m.update({"vonis": v, "alasan": alasan, "referensi": ref})
        out = os.path.splitext(f)[0] + ".suara.json"
        json.dump(m, open(out, "w"), ensure_ascii=False, indent=1)
        hasil[f] = m
        print(f"{v.upper():6} {f}")
        print("       " + json.dumps({k: m[k] for k in m if k not in ("referensi", "alasan", "vonis")}))
        for a in alasan:
            print("       - " + a)
    return 0


if __name__ == "__main__":
    sys.exit(main())
