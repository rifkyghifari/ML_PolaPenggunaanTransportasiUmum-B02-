"""Pemeriksaan reproducibility proyek B02 (Kelompok 4).

Menjalankan ulang seluruh notebook (notebooks/01 sampai 09) secara berurutan di salinan sementara
repository, lalu membandingkan setiap file hasil dengan file yang tersimpan di repository.
File di repository TIDAK diubah.

Cara pakai (dari folder utama repository, environment sudah terpasang):
    python reproducibility/cek_reproduksi.py

Aturan perbandingan:
- CSV: kolom yang namanya mengandung "waktu" (waktu komputasi) diabaikan; angka dibandingkan dengan
  toleransi relatif 1e-6.
- JSON: kunci yang mengandung "md5", "waktu", "os", atau "versi" (nomor versi library) diabaikan; angka
  dibandingkan dengan toleransi yang sama.
Kode keluar 0 jika semua file sama, 1 jika ada yang berbeda.
"""
import json
import math
import shutil
import sys
import tempfile
import time
from pathlib import Path

import nbformat
import pandas as pd
from nbclient import NotebookClient

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
from src.data_preprocessing import BERKAS_MILESTONE, lokasi  # noqa: E402

ABAIKAN_KUNCI = ("md5", "waktu", "os", "versi")
RTOL = 1e-6
RINGKASAN = ["models/model_config.json", "reproducibility/experiment_config.json"]


def sama_nilai(a, b):
    if isinstance(a, dict) and isinstance(b, dict):
        kunci = {k for k in set(a) | set(b) if not any(x in k.lower() for x in ABAIKAN_KUNCI)}
        return all(k in a and k in b and sama_nilai(a[k], b[k]) for k in kunci)
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(sama_nilai(x, y) for x, y in zip(a, b))
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool):
        return math.isclose(a, b, rel_tol=RTOL, abs_tol=1e-12) or (math.isnan(a) and math.isnan(b))
    return a == b


def bandingkan(asli, baru):
    if not baru.exists():
        return "TIDAK DIBUAT"
    if asli.suffix == ".csv":
        a, b = pd.read_csv(asli), pd.read_csv(baru)
        buang = [c for c in a.columns if "waktu" in c.lower()]
        try:
            pd.testing.assert_frame_equal(a.drop(columns=buang), b.drop(columns=buang, errors="ignore"),
                                          check_exact=False, rtol=RTOL)
            return "sama" + (" (tanpa kolom waktu)" if buang else "")
        except AssertionError:
            return "BERBEDA"
    if asli.suffix == ".json":
        return "sama" if sama_nilai(json.loads(asli.read_text(encoding="utf-8")),
                                    json.loads(baru.read_text(encoding="utf-8"))) else "BERBEDA"
    return "sama" if asli.read_bytes() == baru.read_bytes() else "BERBEDA"


def main():
    tmp = Path(tempfile.mkdtemp(prefix="cek_reproduksi_"))
    shutil.copytree(REPO / "src", tmp / "src", ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copytree(REPO / "data" / "raw", tmp / "data" / "raw")
    (tmp / "notebooks").mkdir()
    for nb_path in sorted((REPO / "notebooks").glob("0*.ipynb")):
        shutil.copy(nb_path, tmp / "notebooks")
    hasil = []
    try:
        for nb_path in sorted((tmp / "notebooks").glob("0*.ipynb")):
            nb = nbformat.read(nb_path, as_version=4)
            t0 = time.perf_counter()
            print(f"Menjalankan notebooks/{nb_path.name} ...", flush=True)
            NotebookClient(nb, timeout=3600, kernel_name="python3",
                           resources={"metadata": {"path": str(tmp / "notebooks")}}).execute()
            print(f"  selesai dalam {time.perf_counter() - t0:.0f} detik", flush=True)
        for m, daftar in BERKAS_MILESTONE.items():
            for nama in daftar:
                asli = lokasi(m, nama)
                relatif = asli.relative_to(REPO)
                hasil.append({"milestone": m, "file": str(relatif), "status": bandingkan(asli, tmp / relatif)})
        for relatif in RINGKASAN:
            hasil.append({"milestone": "ringkasan", "file": relatif,
                          "status": bandingkan(REPO / relatif, tmp / relatif)})
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    tabel = pd.DataFrame(hasil)
    pd.set_option("display.width", 200)
    print(tabel.to_string(index=False))
    utama = tabel[tabel["milestone"] != "ringkasan"]
    gagal = tabel[~tabel["status"].str.startswith("sama")]
    print(f"\n{utama['status'].str.startswith('sama').sum()} dari {len(utama)} file hasil M1-M7 tereproduksi; "
          f"berkas ringkasan sama: {(tabel['milestone'] == 'ringkasan').sum() - (gagal['milestone'] == 'ringkasan').sum()}"
          f" dari {len(RINGKASAN)}.")
    sys.exit(1 if len(gagal) else 0)


if __name__ == "__main__":
    main()
