"""Lokasi data dan hasil, pemuatan data, serta preprocessing data harian (Milestone 1).

Semua notebook memakai modul ini agar lokasi file dan langkah preprocessing sama di seluruh proyek.
"""
from fnmatch import fnmatch
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA_RAW = ROOT / "data" / "raw" / "jumlah-penumpang-angkutan-umum-yang-terlayani-per-hari-komponen-data.xls"
DATA_PROCESSED = ROOT / "data" / "processed"
KOLOM = "jumlah_penumpang_per_hari"

FOLDER_KELUARAN = [
    DATA_PROCESSED,
    ROOT / "experiments" / "baseline", ROOT / "experiments" / "candidate_models",
    ROOT / "experiments" / "feature_experiments", ROOT / "experiments" / "hyperparameter_tuning",
    ROOT / "experiments" / "model_comparison",
    ROOT / "results" / "figures", ROOT / "results" / "tables", ROOT / "results" / "evaluation",
    ROOT / "results" / "error_analysis",
    ROOT / "models" / "final_model", ROOT / "reproducibility",
]

# Folder tujuan setiap file hasil, dikelompokkan menurut milestone yang menghasilkannya.
# Nama file sama dengan versi per milestone; konfigurasi_eksperimen.json diberi akhiran _m2 ... _m7.
_FOLDER_DEFAULT = {
    2: "experiments/candidate_models",
    3: "experiments/feature_experiments",
    4: "experiments/feature_experiments",
    5: "results/error_analysis",
}
_FOLDER_KHUSUS = {
    1: {"penumpang_raw.csv": "data/processed", "fitur_moda.csv": "data/processed",
        "hasil_eksperimen_milestone1.csv": "experiments/baseline"},
    6: {"hasil_tuning_semua.csv": "experiments/hyperparameter_tuning",
        "hyperparameter_terbaik.json": "experiments/hyperparameter_tuning",
        "pengaruh_hyperparameter.csv": "experiments/hyperparameter_tuning",
        "hari_libur_terdeteksi_tau0.7.csv": "experiments/hyperparameter_tuning",
        "konfigurasi_eksperimen.json": "experiments/hyperparameter_tuning",
        "perbandingan_model_milestone6.csv": "experiments/model_comparison",
        "model_comparison_matrix.csv": "experiments/model_comparison",
        "label_model_final.csv": "models/final_model",
        "centroid_model_final.csv": "models/final_model"},
    7: {"ringkasan_perjalanan_proyek.csv": "results/tables", "ringkasan_data_per_moda.csv": "results/tables",
        "evaluasi_final.csv": "results/evaluation", "evaluasi_final_per_moda.csv": "results/evaluation",
        "interpretasi_profil_cluster.csv": "results/evaluation", "kepentingan_fitur.csv": "results/evaluation",
        "profil_waktu_cluster.csv": "results/evaluation", "profil_waktu_moda.csv": "results/evaluation",
        "ringkasan_robustness.csv": "results/evaluation", "robustness_bootstrap.csv": "results/evaluation",
        "robustness_temporal.csv": "results/evaluation", "konfigurasi_eksperimen.json": "results/evaluation",
        "analisis_kesalahan_mingguan.csv": "results/error_analysis",
        "ringkasan_kesalahan_per_moda.csv": "results/error_analysis",
        "ringkasan_kesalahan_per_kondisi.csv": "results/error_analysis",
        "kesalahan_kapal_per_bulan.csv": "results/error_analysis",
        "lingkungan_dan_reproduksi.json": "reproducibility"},
}
# Daftar lengkap file hasil setiap milestone (dipakai untuk sidik jari MD5 dan pemeriksaan reproduksi)
BERKAS_MILESTONE = {
    1: ["fitur_moda.csv", "hasil_eksperimen_milestone1.csv", "penumpang_raw.csv"],
    2: ["hdbscan_per_moda.csv", "konfigurasi_eksperimen.json", "perbandingan_model_milestone2.csv",
        "stabilitas_5fold_milestone2.csv", "tuning_hdbscan.csv"],
    3: ["dokumentasi_fitur.csv", "fitur_sebelum_sesudah.csv", "konfigurasi_eksperimen.json",
        "kscan_per_konfigurasi.csv", "perbandingan_fitur_milestone3.csv", "seleksi_per_fold.csv",
        "stabilitas_5fold_milestone3.csv"],
    4: ["dokumentasi_representasi.csv", "konfigurasi_eksperimen.json", "kscan_milestone4.csv",
        "leave_one_moda_out_milestone4.csv", "partisi_deret_waktu_per_k.csv", "perbandingan_model_milestone4.csv",
        "stabilitas_5fold_milestone4.csv"],
    5: ["analisis_segmen.csv", "konfigurasi_eksperimen.json", "learning_curve.csv", "penugasan_bulanan.csv",
        "penugasan_mingguan.csv", "robustness_init.csv", "robustness_moda_berubah_noise_fitur.csv",
        "robustness_noise_fitur.csv", "robustness_noise_harian.csv", "robustness_per_bulan.csv",
        "robustness_skenario_data.csv", "sensitivitas_ambang_margin.csv", "sensitivitas_parameter.csv"],
    6: sorted(_FOLDER_KHUSUS[6]),
    7: sorted(_FOLDER_KHUSUS[7]),
}


def _nama_berkas(milestone, nama):
    if nama == "konfigurasi_eksperimen.json":
        return f"konfigurasi_eksperimen_m{milestone}.json"
    return nama


def folder_relatif(milestone, nama):
    """Folder (relatif terhadap akar repository) untuk file hasil milestone tertentu."""
    if milestone in _FOLDER_KHUSUS:
        khusus = _FOLDER_KHUSUS[milestone]
        if nama in khusus:
            return khusus[nama]
        cocok = {v for k, v in khusus.items() if fnmatch(k, nama)}
        if len(cocok) == 1:
            return cocok.pop()
        raise KeyError(f"File {nama} milestone {milestone} tidak ada di tabel pemetaan")
    return _FOLDER_DEFAULT[milestone]


def lokasi(milestone, nama):
    """Path lengkap file hasil `nama` yang dihasilkan oleh milestone `milestone`."""
    return ROOT / folder_relatif(milestone, nama) / _nama_berkas(milestone, nama)


def berkas_milestone(milestone):
    """Semua file hasil milestone tertentu yang sudah ada, berurutan menurut nama asli."""
    return [lokasi(milestone, n) for n in BERKAS_MILESTONE[milestone] if lokasi(milestone, n).exists()]


def siapkan_folder():
    for folder in FOLDER_KELUARAN:
        folder.mkdir(parents=True, exist_ok=True)


# ---------------------------------------------------------------------------------------------
# Pemuatan dan preprocessing data harian (Milestone 1)
# ---------------------------------------------------------------------------------------------
def muat_data(path=DATA_RAW):
    """Membaca file .xls Satu Data Jakarta (tabel HTML) dan merapikan tipe kolom."""
    df = pd.read_html(path)[0].copy()
    df["tanggal"] = pd.to_datetime(df["tanggal"])
    df["jenis_moda"] = df["jenis_moda"].astype(str)
    return df


def tambah_fitur_waktu(df):
    """Fitur waktu dasar untuk eksplorasi: weekday/weekend dan bulan (Milestone 1, EDA)."""
    df["is_weekend"] = (df["tanggal"].dt.dayofweek >= 5).astype(int)
    df["tipe_hari"] = df["is_weekend"].map({0: "Weekday", 1: "Weekend"})
    df["bulan_tahun"] = df["tanggal"].dt.to_period("M").astype(str)
    return df


def bersihkan(df, kolom=KOLOM):
    """Nilai 0 KRL dan KCI Commuter Bandara (16-17 Des 2024) dianggap tidak tercatat (NaN)."""
    df_clean = df.copy()
    mask_missing = (df_clean[kolom] == 0) & df_clean["jenis_moda"].isin(["KRL", "KCI COMMUTER BANDARA"])
    df_clean.loc[mask_missing, kolom] = np.nan
    return df_clean
