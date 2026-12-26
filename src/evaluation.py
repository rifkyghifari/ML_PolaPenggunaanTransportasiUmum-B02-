"""Evaluasi clustering: silhouette aman, penugasan ke centroid, dan cross-validation train/validasi (Milestone 6)."""
import time

import numpy as np
import pandas as pd
from scipy.spatial.distance import cdist
from sklearn.metrics import adjusted_rand_score, silhouette_score
from sklearn.model_selection import KFold
from sklearn.preprocessing import StandardScaler

from .feature_engineering import KONFIG_FITUR, fitur
from .models import SEED, buat_model


def label_noise_tunggal(lab):
    """Setiap titik noise HDBSCAN (-1) dijadikan cluster beranggota satu."""
    lab = np.asarray(lab).copy()
    berikut = lab.max() + 1 if (lab >= 0).any() else 0
    for i in np.where(lab == -1)[0]:
        lab[i] = berikut
        berikut += 1
    return lab


def sil_aman(x, lab):
    """Silhouette jika jumlah cluster valid (2 sampai n-1), selain itu NaN."""
    n = len(np.unique(lab))
    return silhouette_score(x, lab) if 2 <= n <= len(x) - 1 else np.nan


def tugaskan(x_baru, x_latih, lab_latih):
    """Penugasan ke centroid cluster hasil latih (noise HDBSCAN = centroid tersendiri).
    Cara yang sama dipakai untuk semua model agar skor validasi sebanding."""
    lab_s = label_noise_tunggal(lab_latih)
    kode = np.unique(lab_s)
    pusat = np.vstack([x_latih[lab_s == c].mean(axis=0) for c in kode])
    return kode[cdist(x_baru, pusat).argmin(axis=1)]


def siapkan_fold(df_clean, moda, seed=SEED):
    """KFold 5 pada tanggal unik (sama dengan Milestone 1-5) dan fitur per fold untuk setiap konfigurasi fitur.
    Fitur latih dari hari train, fitur validasi dari hari validasi; StandardScaler di-fit pada fold train saja."""
    tanggal = np.sort(df_clean["tanggal"].unique())
    kf = KFold(n_splits=5, shuffle=True, random_state=seed)
    fold = list(kf.split(tanggal))
    cache = {}
    for i, (tr, va) in enumerate(fold):
        d_tr = df_clean[df_clean["tanggal"].isin(tanggal[tr])]
        d_va = df_clean[df_clean["tanggal"].isin(tanggal[va])]
        for kf_ in KONFIG_FITUR:
            f_tr, f_va = fitur(d_tr, kf_).loc[moda], fitur(d_va, kf_).loc[moda]
            sc = StandardScaler().fit(f_tr)            # scaler di-fit pada fold train saja
            cache[(i, kf_)] = (sc.transform(f_tr), sc.transform(f_va))
    return tanggal, fold, cache


def evaluasi_cv(nama, p, fold, cache):
    """Skor per fold: silhouette train dan validasi, konsistensi train-validasi (ARI), jumlah cluster, noise, waktu fit."""
    baris = []
    for i in range(len(fold)):
        x_tr, x_va = cache[(i, p["fitur"])]
        t0 = time.perf_counter()
        lab_tr = buat_model(nama, p).fit_predict(x_tr)
        waktu = time.perf_counter() - t0
        lab_va = tugaskan(x_va, x_tr, lab_tr)
        baris.append({"sil_train": sil_aman(x_tr, label_noise_tunggal(lab_tr)),
                      "sil_val": sil_aman(x_va, lab_va),
                      "konsistensi_ARI": adjusted_rand_score(label_noise_tunggal(lab_tr), lab_va),
                      "cluster": len(set(lab_tr.tolist()) - {-1}), "noise": int((lab_tr == -1).sum()),
                      "waktu_fit_ms": 1000 * waktu})
    return pd.DataFrame(baris)
