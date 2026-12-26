"""Seleksi fitur tanpa label (Milestone 3)."""
import numpy as np
import pandas as pd
from sklearn.metrics import adjusted_rand_score, silhouette_score

from .feature_engineering import matriks, turunkan

AMBANG_KORELASI = 0.8


def seleksi_fitur(dasar_df, kolom_awal, kmeans, ambang=AMBANG_KORELASI):
    """Seleksi fitur tanpa label, dua tahap:
    Tahap 1 (filter redundansi): selama ada pasangan dengan |Spearman| >= ambang, hapus fitur yang
            rata-rata |korelasi|-nya ke fitur lain lebih besar.
    Tahap 2 (eliminasi mundur): hapus satu fitur jika partisi K-Means k = 4 TIDAK berubah (ARI = 1);
            dari fitur yang dapat dihapus, pilih yang memberi silhouette tertinggi; berhenti jika setiap
            penghapusan mengubah partisi.
    `kmeans` adalah fungsi x -> label (K-Means dengan parameter Milestone 2).
    Seluruh langkah hanya memakai data yang diberikan (dipanggil ulang di setiap fold)."""
    kolom_aktif = list(kolom_awal)
    log = []
    while len(kolom_aktif) > 1:
        r = turunkan(dasar_df, kolom_aktif).corr("spearman").abs()
        r = r.where(~np.eye(len(kolom_aktif), dtype=bool), 0.0)
        if r.values.max() < ambang:
            break
        i, j = np.unravel_index(r.values.argmax(), r.shape)
        a, b = kolom_aktif[i], kolom_aktif[j]
        hapus = a if r[a].mean() > r[b].mean() else b
        log.append({"tahap": "1. filter korelasi", "fitur_dihapus": hapus,
                    "alasan": f"|Spearman| {a} vs {b} = {r.values.max():.2f}"})
        kolom_aktif.remove(hapus)
    while len(kolom_aktif) > 1:
        dasar_lab = kmeans(matriks(dasar_df, kolom_aktif))
        bisa = []
        for c in kolom_aktif:
            sisa = [x for x in kolom_aktif if x != c]
            xs = matriks(dasar_df, sisa)
            lab = kmeans(xs)
            if adjusted_rand_score(dasar_lab, lab) == 1.0:
                bisa.append((silhouette_score(xs, lab), c))
        if not bisa:
            break
        s, c = max(bisa)
        log.append({"tahap": "2. eliminasi mundur", "fitur_dihapus": c,
                    "alasan": f"partisi tetap (ARI = 1), silhouette tanpa fitur ini = {s:.3f}"})
        kolom_aktif.remove(c)
    return kolom_aktif, pd.DataFrame(log)
