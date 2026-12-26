"""Pembentukan fitur per moda.

- Milestone 1: fitur awal (rata-rata penumpang, rasio weekend/weekday, CV harian) dan preprocessor log + scaling.
- Milestone 3: fitur dasar tambahan (CV bulanan, CV mingguan, rasio puncak) dan katalog transformasi.
- Milestone 6: konfigurasi fitur sebagai hyperparameter, termasuk deteksi hari libur dari data.
- Milestone 7: fitur B1 model final.
"""
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import FunctionTransformer, StandardScaler

from .data_preprocessing import KOLOM

# ---------------------------------------------------------------------------------------------
# Milestone 1
# ---------------------------------------------------------------------------------------------
FITUR_M1 = ["rata_penumpang", "rasio_weekend_weekday", "cv_harian"]
NAMA_FITUR_M1 = ["log_rata_penumpang", "rasio_weekend_weekday", "cv_harian"]


def fitur_moda_m1(df_clean, kolom=KOLOM):
    """Agregasi data harian menjadi satu baris per moda (Milestone 1, Langkah 2)."""
    df_clean["is_weekend"] = (df_clean["tanggal"].dt.dayofweek >= 5).astype(int)
    grup = df_clean.groupby("jenis_moda")[kolom]
    data_moda = pd.DataFrame({
        "jumlah_hari_valid": grup.count(),
        "rata_penumpang": grup.mean(),
        "rata_weekday": df_clean[df_clean["is_weekend"] == 0].groupby("jenis_moda")[kolom].mean(),
        "rata_weekend": df_clean[df_clean["is_weekend"] == 1].groupby("jenis_moda")[kolom].mean(),
        "cv_harian": grup.std() / grup.mean(),
    })
    data_moda["rasio_weekend_weekday"] = data_moda["rata_weekend"] / data_moda["rata_weekday"]
    return data_moda


def buat_preprocessor():
    """Log-transform rata-rata penumpang lalu StandardScaler untuk ketiga fitur (Milestone 1, Langkah 3)."""
    return ColumnTransformer([
        ("log_skala", Pipeline([
            ("log", FunctionTransformer(np.log1p)),
            ("scaler", StandardScaler()),
        ]), ["rata_penumpang"]),
        ("skala", StandardScaler(), ["rasio_weekend_weekday", "cv_harian"]),
    ])


# ---------------------------------------------------------------------------------------------
# Milestone 3
# ---------------------------------------------------------------------------------------------
def hitung_fitur_dasar(d, kolom=KOLOM):
    """Fitur dasar per moda dari data harian.
    3 fitur Milestone 1 (rumus sama) + 3 fitur kandidat baru Milestone 3."""
    g = d.groupby("jenis_moda")[kolom]
    f = pd.DataFrame({
        # --- fitur Milestone 1 ---
        "rata_penumpang": g.mean(),
        "rasio_weekend_weekday": (d[d["is_weekend"] == 1].groupby("jenis_moda")[kolom].mean()
                                  / d[d["is_weekend"] == 0].groupby("jenis_moda")[kolom].mean()),
        "cv_harian": g.std() / g.mean(),
    })
    # --- fitur baru Milestone 3 ---
    bulanan = d.groupby(["jenis_moda", "bulan"])[kolom].mean().unstack()
    f["cv_bulanan"] = bulanan.std(axis=1) / bulanan.mean(axis=1)          # variasi musiman (antarbulan)
    per_hari = d.groupby(["jenis_moda", "hari"])[kolom].mean().unstack()
    f["cv_mingguan"] = per_hari.std(axis=1) / per_hari.mean(axis=1)       # kuatnya siklus 7 hari
    f["rasio_puncak"] = g.quantile(0.95) / g.median()                     # intensitas hari puncak
    return f


# Katalog fitur model: nama fitur -> (fitur dasar, transformasi per baris)
# Transformasi log tidak punya parameter yang dipelajari dari data, sehingga aman dari leakage.
KATALOG = {
    "log_rata_penumpang":        ("rata_penumpang", np.log1p),
    "rasio_weekend_weekday":     ("rasio_weekend_weekday", None),
    "log_rasio_weekend_weekday": ("rasio_weekend_weekday", np.log),
    "cv_harian":                 ("cv_harian", None),
    "cv_bulanan":                ("cv_bulanan", None),
    "cv_mingguan":               ("cv_mingguan", None),
    "log_rasio_puncak":          ("rasio_puncak", np.log),
}


def turunkan(dasar, kolom_model):
    """Bentuk tabel fitur model (sebelum scaling) dari fitur dasar."""
    out = pd.DataFrame(index=dasar.index)
    for nama in kolom_model:
        sumber, fn = KATALOG[nama]
        out[nama] = fn(dasar[sumber]) if fn is not None else dasar[sumber]
    return out


def matriks(dasar, kolom_model):
    """Fitur model + StandardScaler. Scaler di-fit hanya pada data yang diberikan (per fold di uji 5-fold)."""
    return StandardScaler().fit_transform(turunkan(dasar, kolom_model))


# ---------------------------------------------------------------------------------------------
# Milestone 6: konfigurasi fitur sebagai hyperparameter
# ---------------------------------------------------------------------------------------------
KOMUTER = ["KRL", "MRT", "TRANSJAKARTA"]   # moda yang tercatat di seluruh periode


def deteksi_libur(d, tau, kolom=KOLOM):
    """Hari kerja (Senin-Jumat) yang terdeteksi sebagai hari libur dari data itu sendiri:
    indeks penumpang komuter (rata-rata KRL, MRT, TransJakarta yang dinormalisasi) < tau x median
    hari yang sama dalam 9 minggu di sekitarnya. Hanya memakai hari di d (tanpa kalender eksternal)."""
    kom = d[d["jenis_moda"].isin(KOMUTER)].pivot(index="tanggal", columns="jenis_moda", values=kolom)
    indeks = (kom / kom.mean()).mean(axis=1)
    hari = indeks.index.dayofweek
    acuan = pd.Series(index=indeks.index, dtype=float)
    for h in range(7):
        s = indeks[hari == h]
        acuan[s.index] = s.rolling(9, center=True, min_periods=4).median()
    rasio = indeks / acuan
    return set(rasio[(rasio < tau) & (hari < 5)].index)


KONFIG_FITUR = {
    "A":         {"rasio": "weekend", "log_rasio": False, "tau": None},   # fitur asli Milestone 1
    "B1":        {"rasio": "weekend", "log_rasio": True,  "tau": None},   # fitur terpilih Milestone 3
    "B1-libur0.6": {"rasio": "libur", "log_rasio": True, "tau": 0.6},     # rencana optimasi Milestone 5
    "B1-libur0.7": {"rasio": "libur", "log_rasio": True, "tau": 0.7},
    "B1-libur0.8": {"rasio": "libur", "log_rasio": True, "tau": 0.8},
}


def fitur(d, konfig, libur=None, kolom=KOLOM):
    """Fitur per moda untuk satu konfigurasi fitur (A, B1, atau B1 + hari libur terdeteksi)."""
    k = KONFIG_FITUR[konfig]
    if k["rasio"] == "libur" and libur is None:
        libur = deteksi_libur(d, k["tau"], kolom)
    hari_libur = d["tanggal"].dt.dayofweek.isin([5, 6])
    if k["rasio"] == "libur":
        hari_libur = hari_libur | d["tanggal"].isin(libur)
    g = d.groupby("jenis_moda")[kolom]
    rasio = d[hari_libur].groupby("jenis_moda")[kolom].mean() / d[~hari_libur].groupby("jenis_moda")[kolom].mean()
    with np.errstate(divide="ignore", invalid="ignore"):
        return pd.DataFrame({"log_rata_penumpang": np.log1p(g.mean()),
                             "rasio_libur": np.log(rasio) if k["log_rasio"] else rasio,
                             "cv_harian": g.std() / g.mean()})


# ---------------------------------------------------------------------------------------------
# Milestone 7: fitur model final
# ---------------------------------------------------------------------------------------------
FITUR_B1 = ["log_rata_penumpang", "log_rasio_weekend_weekday", "cv_harian"]


def fitur_b1(d, kolom=KOLOM):
    """Fitur B1 per moda (sama dengan M3-M6): log1p rata-rata, log rasio Sabtu-Minggu/hari kerja, CV harian."""
    akhir_pekan = d["tanggal"].dt.dayofweek >= 5
    g = d.groupby("jenis_moda")[kolom]
    rasio = d[akhir_pekan].groupby("jenis_moda")[kolom].mean() / d[~akhir_pekan].groupby("jenis_moda")[kolom].mean()
    with np.errstate(divide="ignore", invalid="ignore"):
        return pd.DataFrame({FITUR_B1[0]: np.log1p(g.mean()), FITUR_B1[1]: np.log(rasio), FITUR_B1[2]: g.std() / g.mean()})
