# Project Overview

| | |
|---|---|
| **Project ID** | B02 |
| **Judul** | Pengelompokan Pola Penggunaan Transportasi Umum Jakarta Berdasarkan Waktu dan Jenis Layanan Menggunakan Clustering |
| **Topik** | Pola Penggunaan Transportasi Umum Berdasarkan Waktu dan Jenis Layanan |
| **Metode** | Clustering (unsupervised learning) |
| **Repository** | https://github.com/rifkyghifari/ML_PolaPenggunaanTransportasiUmum-B02-.git |
| **Mata kuliah** | Pembelajaran Mesin, Semester Ganjil TA 2026-2027 |
| **Kelas** | IF-B Pagi |
| **Kelompok** | 4 |
| **Dataset** | Jumlah Penumpang Angkutan Umum yang Terlayani per Hari (Satu Data Jakarta) |

## Anggota

| No | Nama | NIM |
|---|---|---|
| 1 | Rifky Ghifari Siregar | 231112918 |
| 2 | Indra Jeremia Tinambunan | 231112760 |
| 3 | Selamet Riyadi | 231112132 |

## Ringkasan

Proyek ini mengelompokkan 8 jenis moda angkutan umum Jakarta (TransJakarta, KRL, MIKROTRANS, MRT, Bus Sekolah, KCI Commuter Bandara, LRT, dan Kapal) berdasarkan skala penumpang, rasio penumpang akhir pekan terhadap hari kerja, dan kestabilan harian.

**Model final:** K-Means k = 4 dengan fitur B1 (`log_rata_penumpang`, `log_rasio_weekend_weekday`, `cv_harian`), `init = k-means++`, `n_init = 10`, `random_state = 42`. Silhouette validasi 0,534 ± 0,006, dibandingkan baseline K-Means k = 3 sebesar 0,432 ± 0,014.

| Cluster | Anggota | Ciri utama |
|---|---|---|
| C0 Komuter massal | KRL, MIKROTRANS, MRT, TransJakarta | volume besar, turun sekitar 30% saat akhir pekan, stabil |
| C1 Layanan sekolah | Bus Sekolah | hampir tidak beroperasi Sabtu-Minggu dan saat libur sekolah |
| C2 Layanan khusus stabil | KCI Bandara, LRT | volume kecil, hampir sama setiap hari |
| C3 Rekreasi | Kapal | naik hampir tiga kali lipat saat akhir pekan, paling tidak stabil |

## Tahapan proyek

| Milestone | Isi | Notebook | Laporan |
|---|---|---|---|
| M1 (UTS) | Data understanding, EDA, preprocessing, baseline, kandidat model, validasi | `notebooks/01` s.d. `05` | `reports/` |
| M2 | Model tambahan HDBSCAN, eksperimen komparatif | `notebooks/05_candidate_models.ipynb` | `reports/M2/` |
| M3 | Analisis fitur, feature engineering, feature selection | `notebooks/06_advanced_experiments.ipynb` | `reports/M3/` |
| M4 | Representasi deret waktu dan PCA | `notebooks/06_advanced_experiments.ipynb` | `reports/M4/` |
| M5 | Evaluasi diagnostik (6 eksperimen) | `notebooks/06_advanced_experiments.ipynb` | `reports/M5/` |
| M6 | Hyperparameter tuning, perbandingan, model final | `notebooks/07_hyperparameter_tuning.ipynb`, `08_model_comparison.ipynb` | `reports/M6/` |
| M7 | Interpretasi, error analysis, robustness, reproducibility | `notebooks/09_final_model_evaluation.ipynb` | `reports/M7/` |
| Final | Final Project Presentation Report | - | `reports/final_report/` |
