"""Definisi model: baseline, kandidat, dan search space hyperparameter (Milestone 6)."""
from sklearn.cluster import HDBSCAN, AgglomerativeClustering, KMeans
from sklearn.mixture import GaussianMixture

from .feature_engineering import KONFIG_FITUR

SEED = 42   # dipakai di seluruh proyek

# Baseline (dipertahankan, tidak di-tuning): K-Means k = 3 dengan fitur asli A (Milestone 1)
BASELINE = {"model": "K-Means", "fitur": "A", "params": {"n_clusters": 3, "init": "k-means++"}}

# Search space: fitur diperlakukan sebagai hyperparameter bersama untuk semua kandidat
RUANG = {
    "K-Means": {"fitur": list(KONFIG_FITUR), "n_clusters": [2, 3, 4, 5, 6], "init": ["k-means++", "random"]},
    "Agglomerative": {"fitur": list(KONFIG_FITUR), "n_clusters": [2, 3, 4, 5, 6],
                      "linkage": ["ward", "complete", "average", "single"]},
    "GMM": {"fitur": list(KONFIG_FITUR), "n_components": [2, 3, 4, 5, 6],
            "covariance_type": ["full", "tied", "diag", "spherical"], "reg_covar": [1e-3, 1e-2]},
    "HDBSCAN": {"fitur": list(KONFIG_FITUR), "min_cluster_size": [2, 3, 4], "min_samples": [1, 2, 3],
                "cluster_selection_method": ["eom", "leaf"], "cluster_selection_epsilon": [0.0, 0.5]},
}


def buat_model(nama, p, seed=SEED):
    """Objek model dari nama keluarga algoritma dan kombinasi hyperparameter (kunci 'fitur' diabaikan)."""
    p = {k: v for k, v in p.items() if k != "fitur"}
    if nama == "K-Means":
        return KMeans(n_init=10, random_state=seed, **p)
    if nama == "Agglomerative":
        return AgglomerativeClustering(**p)
    if nama == "GMM":
        return GaussianMixture(n_init=5, random_state=seed, **p)
    if nama == "HDBSCAN":
        return HDBSCAN(copy=True, **p)


def jumlah_parameter(nama, p, d=3):
    """Parameter yang dipelajari dari data (d = jumlah fitur). Agglomerative dan HDBSCAN non-parametrik."""
    if nama == "K-Means":
        return p["n_clusters"] * d                                   # koordinat centroid
    if nama == "GMM":
        k = p["n_components"]
        kov = {"full": k * d * (d + 1) // 2, "tied": d * (d + 1) // 2, "diag": k * d, "spherical": k}
        return k * d + kov[p["covariance_type"]] + (k - 1)           # mean + kovarians + bobot
    return 0
