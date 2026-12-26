# Pengelompokan Pola Penggunaan Transportasi Umum Jakarta Berdasarkan Waktu dan Jenis Layanan Menggunakan Clustering

| | |
|---|---|
| **Project ID** | B02 |
| **Topik** | Pola Penggunaan Transportasi Umum Berdasarkan Waktu dan Jenis Layanan |
| **Kelas** | IF-B Pagi |
| **Kelompok** | 4 |
| **Metode** | Clustering (unsupervised learning) |
| **Repository** | https://github.com/rifkyghifari/ML_PolaPenggunaanTransportasiUmum-B02-.git |

## Anggota
| No | Nama | NIM |
|---|---|---|
| 1 | Rifky Ghifari Siregar | 231112918 |
| 2 | Indra Jeremia Tinambunan | 231112760 |
| 3 | Selamet Riyadi | 231112132 |

## Deskripsi Masalah
Jumlah penumpang angkutan umum Jakarta berbeda sangat jauh antarmoda, dan pola hari kerja dibandingkan akhir pekan juga berbeda. Belum diketahui apakah moda-moda ini dapat dikelompokkan berdasarkan pola penggunaannya.

Proyek ini mengelompokkan 8 jenis moda angkutan umum (TransJakarta, KRL, MIKROTRANS, MRT, Bus Sekolah, KCI Commuter Bandara, LRT, dan Kapal) berdasarkan skala penumpang, rasio penumpang akhir pekan terhadap hari kerja, dan kestabilan harian. Pendekatan yang dipakai adalah clustering tanpa label.

**Dataset:** Jumlah Penumpang Angkutan Umum yang Terlayani per Hari, [Satu Data Jakarta](https://satudata.jakarta.go.id/open-data/detail?kategori=dataset&page_url=jumlah-penumpang-angkutan-umum-yang-terlayani-perhari&data_no=1) (1 Jan 2024 – 31 Agu 2026).

## Status Milestone
| Milestone | Pertemuan | Isi | Folder | Status |
|---|---|---|---|---|
| 1 (UTS) | s.d. UTS | Data understanding, preprocessing, baseline, kandidat model, validasi | `reports/` | Selesai |
| 2 | 9 | Model tambahan (HDBSCAN), eksperimen komparatif, analisis hasil | `reports/M2/` | Selesai |
| 3 | 10 | Analisis fitur, feature engineering, feature selection, eksperimen fitur A-D | `reports/M3/` | Selesai |
| 4 | 11 | Diagnosis model, representasi deret waktu, eksperimen A/B/C, rekomendasi P12 | `reports/M4/` | Selesai |
| 5 | 12 | Evaluasi lanjutan dan analisis diagnostik (6 eksperimen), rencana optimasi | `reports/M5/` | Selesai |
| 6 | 13 | Hyperparameter tuning (Grid Search, 4 keluarga model, 530 kombinasi), perbandingan, model final | `reports/M6/` | Selesai |
| 7 | 14 | Interpretasi model final, error analysis, robustness, reproducibility, laporan integrasi, Final Presentation Report | `reports/M7/` | Selesai |

## Ringkasan Hasil
**Milestone 1.** Baseline K-Means k = 3 (silhouette 0,435). K-Means k = 4 terpilih (silhouette 0,533, stabil di 5 fold); Agglomerative Ward/average dan GMM menghasilkan cluster yang sama. Empat kelompok: komuter massal (KRL, MIKROTRANS, MRT, TransJakarta), layanan sekolah (Bus Sekolah), layanan khusus stabil (KCI Bandara, LRT), dan rekreasi (Kapal).

**Milestone 2.** Model tambahan **HDBSCAN** (berbasis kepadatan, tanpa menentukan k) dengan hyperparameter tuning 18 kombinasi. Konfigurasi terpilih (`min_cluster_size=2`, `min_samples=2`, `eom`) menemukan 2 kelompok yang sama dengan Milestone 1 dan menandai **Bus Sekolah dan Kapal sebagai noise** (moda berpola unik). Semua model k = 4 dan HDBSCAN seri pada silhouette 0,533 dan stabil di 5 fold (ARI = 1), lebih baik dari baseline. Detail ada di `reports/M2/`.

**Milestone 3.** Analisis fitur (distribusi, korelasi, drop-column), feature engineering (log rasio weekend/weekday, `cv_bulanan`, `cv_mingguan`, `log_rasio_puncak`), dan seleksi fitur tanpa label (filter korelasi Spearman + eliminasi mundur berbasis struktur). Enam konfigurasi fitur (A, B1, B2, B, C, D) dibandingkan dengan K-Means k = 4 dan HDBSCAN. Partisi K-Means sama di semua konfigurasi. Konfigurasi **B1** (log rasio) sedikit lebih baik dan konsisten di 5 fold (silhouette 0,538 vs 0,533) sehingga dipilih. Penambahan fitur menurunkan silhouette (≈ 0,41), dan seleksi menjadi 2 fitur membuat HDBSCAN kehilangan salah satu moda unik. Detail ada di `reports/M3/`.

**Milestone 4.** Representasi lanjutan berbasis **deret waktu** (indeks harian relatif pada periode bersama 2026) dan representasi gabungan (PCA pola waktu + skala) dibandingkan dengan model terbaik (K-Means k = 4 + fitur B1). Tidak ada peningkatan berarti: representasi gabungan setara (silhouette 0,552 vs 0,550) tetapi tidak stabil pada leave-one-moda-out, sedangkan deret waktu murni kehilangan informasi skala. PCA menunjukkan dua sumbu pola waktu terbesar setara dengan fitur ringkasan (r = 0,88 dan -0,91). Rekomendasi P12: **K-Means k = 4 + B1**, HDBSCAN sebagai pembanding. Detail ada di `reports/M4/`.

**Milestone 5.** Evaluasi diagnostik K-Means k = 4 + B1 melalui enam eksperimen: distribusi kesalahan, segmen, sensitivitas keputusan, silhouette analysis, learning curve (versi clustering), serta robustness dan stabilitas. Model hanya gagal pada **Kapal** (29,5% minggu masuk cluster lain) dan **Bus Sekolah** (7,2%), lebih sering pada minggu libur sekolah, tahun baru, dan Lebaran serta pada bulan sepi Kapal, karena fitur rasio weekend/weekday mengasumsikan libur = Sabtu-Minggu. **MRT** adalah anggota batas (margin ≈ 0,38). Tidak ada indikasi underfitting/overfitting. Model stabil terhadap inisialisasi, bootstrap, noise harian, data bermasalah, dan periode. Rencana optimasi P13: fitur sadar hari libur, laporan keanggotaan dengan tingkat keyakinan, dan profil musiman. Detail ada di `reports/M5/`.

**Milestone 6.** Review validitas M1-M5, lalu Grid Search pada K-Means, Agglomerative, GMM, dan HDBSCAN (530 kombinasi x 5 fold) dengan CV train/validasi pada tanggal; konfigurasi fitur (A, B1, B1 + hari libur terdeteksi) ikut menjadi hyperparameter. Keempat kandidat mencapai partisi dan skor yang sama (silhouette validasi 0,535 ± 0,005); hyperparameter paling berpengaruh adalah jumlah cluster. **Model final: K-Means k = 4 + fitur B1** (0,534 ± 0,006): selisih dengan skor tertinggi (+0,001) jauh di bawah std, lebih sederhana tanpa deteksi libur, tingkat salah mingguan terendah (5,1%), dan punya `predict` bawaan. Detail ada di `reports/M6/`.

**Milestone 7.** Interpretasi, analisis kesalahan, robustness, dan reproducibility model final. Empat cluster dibedakan terutama oleh **skala penumpang** (permutation importance 38% moda pindah), lalu rasio akhir pekan (17%) dan CV harian (19%; tanpa CV partisi tetap sama). Pola waktu: komuter dan Bus Sekolah ramai di hari kerja, layanan khusus merata, Kapal ramai di akhir pekan dan April-Mei. Kesalahan mingguan hanya pada Kapal (29,5%, terkumpul di Maret dan Desember), Bus Sekolah (7,2%, hanya minggu libur sekolah/Lebaran), dan MRT (0,7%). Model stabil pada bootstrap hari (100% partisi sama) dan **validasi temporal**: model yang di-fit pada 2024-2025 menempatkan semua moda 2026, termasuk MIKROTRANS, pada cluster yang sama. MIKROTRANS kemungkinan besar sebelumnya sudah dihitung di dalam TransJakarta, sehingga hasil ini bukan bukti bahwa model berlaku untuk moda yang benar-benar baru. Skrip `reproducibility/cek_reproduksi.py` menjalankan ulang M1-M7 dan mencocokkan 61 file hasil (semua sama). Laporan M7 ada di `reports/M7/` dan Final Project Presentation Report ada di `reports/final_report/`.

## Struktur Repository
Struktur mengikuti ketentuan Final Project. Kode dijalankan dari `notebooks/01` sampai `09`, dengan fungsi bersama di `src/`. Notebook asli setiap milestone disimpan di `reports/` sebagai arsip pekerjaan; lokasi file di dalamnya masih mengikuti susunan folder lama, sehingga untuk menjalankan ulang pakai notebook di `notebooks/`.

```
IF2116-ML-Project-B02/
├── README.md
├── requirements.txt
├── .gitignore
├── docs/
│   ├── project_overview.md          # identitas, ringkasan, tahapan M1-M7
│   ├── problem_formulation.md       # masalah, tujuan, pertanyaan proyek
│   ├── dataset_description.md       # sumber, kolom, karakteristik, kualitas data
│   └── references.md
├── data/
│   ├── README.md
│   ├── raw/                         # file .xls asli Satu Data Jakarta
│   ├── processed/                   # penumpang_raw.csv, fitur_moda.csv
│   └── external/                    # kosong (tidak ada data eksternal)
├── notebooks/
│   ├── 01_data_understanding.ipynb  # M1
│   ├── 02_eda.ipynb                 # M1
│   ├── 03_preprocessing.ipynb       # M1
│   ├── 04_baseline_model.ipynb      # M1
│   ├── 05_candidate_models.ipynb    # M1 kandidat + M2 HDBSCAN
│   ├── 06_advanced_experiments.ipynb  # M3 fitur, M4 representasi, M5 diagnostik
│   ├── 07_hyperparameter_tuning.ipynb # M6 Bagian 0-4
│   ├── 08_model_comparison.ipynb      # M6 Bagian 5-7
│   └── 09_final_model_evaluation.ipynb  # M7
├── src/
│   ├── data_preprocessing.py        # lokasi file, muat data, pembersihan nilai nol
│   ├── feature_engineering.py       # fitur M1, M3, konfigurasi fitur M6, fitur B1
│   ├── feature_selection.py         # seleksi fitur tanpa label (M3)
│   ├── models.py                    # baseline, search space, pembuat model (M6)
│   ├── evaluation.py                # silhouette, penugasan ke centroid, CV train/validasi (M6)
│   └── visualization.py             # penyimpanan grafik
├── experiments/
│   ├── baseline/                    # hasil baseline dan kandidat M1
│   ├── candidate_models/            # HDBSCAN dan perbandingan M2
│   ├── feature_experiments/         # konfigurasi fitur M3, representasi M4
│   ├── hyperparameter_tuning/       # 530 kombinasi, konfigurasi terbaik, pengaruh hyperparameter (M6)
│   └── model_comparison/            # perbandingan kandidat dan model comparison matrix (M6)
├── results/
│   ├── figures/                     # m2_01 ... m7_05 (.png)
│   ├── tables/                      # ringkasan data dan perjalanan proyek (M7)
│   ├── evaluation/                  # evaluasi akhir, interpretasi, robustness (M7)
│   └── error_analysis/              # diagnostik M5 dan analisis kesalahan M7
├── models/
│   ├── final_model/                 # label_model_final.csv, centroid_model_final.csv
│   └── model_config.json            # konfigurasi model final
├── reports/
│   ├── Laporan_UTS_B02_Kelompok4.pdf, UTS_Kelompok4_B02.ipynb   # M1
│   ├── M2/ ... M7/                  # laporan PDF, notebook asli milestone, rencana M2-M5
│   └── final_report/                # Final Project Presentation Report
└── reproducibility/
    ├── environment.txt              # versi persis library saat pengujian
    ├── random_state.md
    ├── experiment_config.json       # konfigurasi eksperimen M2-M7
    ├── run_instructions.md
    ├── lingkungan_dan_reproduksi.json
    ├── cek_reproduksi.py            # menjalankan ulang semua notebook dan mencocokkan hasil
    └── log_cek_reproduksi.txt
```

**Keterhubungan antarmilestone**

| Dari | Membaca | Lewat path |
|---|---|---|
| Milestone 1 | Dataset | `data/raw/` |
| Milestone 2 | Dataset | `data/raw/` |
| Milestone 2 | Hasil eksperimen Milestone 1 | `experiments/baseline/hasil_eksperimen_milestone1.csv` |
| Milestone 2 | Fitur per moda Milestone 1 (pemeriksaan keterlacakan) | `data/processed/fitur_moda.csv` |
| Milestone 3 | Dataset | `data/raw/` |
| Milestone 3 | Fitur Milestone 1 (pemeriksaan keterlacakan) | `data/processed/fitur_moda.csv` |
| Milestone 3 | Parameter model dan hasil Milestone 2 | `experiments/candidate_models/konfigurasi_eksperimen_m2.json`, `perbandingan_model_milestone2.csv` |
| Milestone 4 | Dataset | `data/raw/` |
| Milestone 4 | Parameter model dan hasil Milestone 2 | `experiments/candidate_models/konfigurasi_eksperimen_m2.json`, `perbandingan_model_milestone2.csv`, `hdbscan_per_moda.csv` |
| Milestone 4 | Fitur terbaik dan hasil Milestone 3 | `experiments/feature_experiments/konfigurasi_eksperimen_m3.json`, `perbandingan_fitur_milestone3.csv` |
| Milestone 5 | Dataset | `data/raw/` |
| Milestone 5 | Parameter model (Milestone 2), fitur B1 (Milestone 3), hasil Experiment A (Milestone 4) | `experiments/candidate_models/konfigurasi_eksperimen_m2.json`, `experiments/feature_experiments/konfigurasi_eksperimen_m3.json`, `experiments/feature_experiments/perbandingan_model_milestone4.csv` |
| Milestone 6 | Dataset dan ringkasan hasil M1-M5 | `data/raw/`, `experiments/`, `results/error_analysis/` |
| Milestone 7 | Model final (konfigurasi, label, centroid), hari libur terdeteksi, dan hasil M1-M6 | `experiments/hyperparameter_tuning/konfigurasi_eksperimen_m6.json`, `models/final_model/label_model_final.csv`, `models/final_model/centroid_model_final.csv`, `experiments/hyperparameter_tuning/hari_libur_terdeteksi_tau0.7.csv`, `experiments/`, `results/error_analysis/` |

Karena itu jalankan notebook **berurutan** (`01` sampai `09`), dan jangan mengubah nama atau memindahkan folder.

## Cara Menjalankan
Membutuhkan Python 3.10 atau lebih baru.

```bash
# 1. Clone dan masuk ke folder repo
git clone https://github.com/rifkyghifari/ML_PolaPenggunaanTransportasiUmum-B02-.git
cd ML_PolaPenggunaanTransportasiUmum-B02-

# 2. Buat environment dan pasang library
python -m venv .venv
.venv\Scripts\activate            # Windows
# source .venv/bin/activate       # Mac/Linux
pip install -r requirements.txt

# 3. Buka notebook di VS Code, pilih kernel ".venv", lalu Run All
#    notebooks/01_data_understanding.ipynb sampai notebooks/09_final_model_evaluation.ipynb, berurutan

# 4. (Opsional) periksa reproducibility seluruh proyek: menjalankan M1-M7 di salinan sementara
#    lalu mencocokkan 61 file hasil dengan yang ada di repository (± 2 menit)
python reproducibility/cek_reproduksi.py
```

Setiap notebook harus dijalankan dengan **folder notebook itu sendiri sebagai direktori kerja** (VS Code melakukannya otomatis). Data dibaca dari `data/raw/`, dan semua keluaran disimpan ke folder `data/processed/`, `experiments/`, `results/`, `models/`, dan `reproducibility/`. Seed acak (`42`) dipakai di semua langkah acak. Versi library saat pengujian dicatat di `reproducibility/lingkungan_dan_reproduksi.json` dan `reproducibility/environment.txt` (pakai file ini jika ingin hasil sama sampai digit terakhir).

Notebook Milestone 2 sampai 7 hanya **membaca** file milestone sebelumnya, tidak mengubahnya. Di awal notebook, fitur dan metrik Milestone 1 dihitung ulang lalu dicocokkan otomatis (`assert`) dengan file CSV Milestone 1. Jika ada yang tidak sama, notebook berhenti dengan pesan error.

## Eksperimen Milestone 2
| Bagian notebook | Isi |
|---|---|
| 0. Persiapan | Data dan preprocessing Milestone 1, pemeriksaan keterlacakan |
| 1. Review Initial Experiments | Reproduksi hasil Milestone 1 dan kelemahannya |
| 2. Additional Model Development | HDBSCAN: alasan, tuning 18 kombinasi, konfigurasi terpilih, hasil |
| 3. Comparative Experimentation | Baseline + 4 kandidat Milestone 1 + HDBSCAN, metrik dan 5-fold yang sama |
| 4. Result Analysis | Penyebab hasil, model terbaik, kelebihan/kelemahan, keterbatasan |
| 5. Next-Stage Plan | Rencana Pertemuan 10-14 (juga di `reports/M2/rencana_pertemuan_10-14.md`) |
| 6. Dokumentasi | `experiments/candidate_models/konfigurasi_eksperimen_m2.json` |

## Eksperimen Milestone 3
| Bagian notebook | Isi |
|---|---|
| 0. Persiapan | Data, parameter model dari Milestone 2, pemeriksaan keterlacakan |
| 1. Review | Model kandidat (K-Means k = 4, HDBSCAN) dan permasalahan fitur |
| 2. Feature Analysis | Tipe, missing value, distribusi, korelasi, drop-column, eta² |
| 3. Feature Engineering | Log rasio, `cv_bulanan`, `cv_mingguan`, `log_rasio_puncak`; sebelum vs sesudah |
| 4. Feature Selection | Filter Spearman + eliminasi mundur; kepekaan ambang |
| 5. Comparative Experimentation | Konfigurasi A, B (ablasi B1, B2), C, D; data penuh + 5-fold dengan seleksi diulang per fold |
| 6. Result Analysis | Jawaban 6 pertanyaan panduan dan keputusan konfigurasi fitur |
| 7. Rencana dan dokumentasi | Rencana Pertemuan 11-14, `experiments/feature_experiments/konfigurasi_eksperimen_m3.json` |

## Eksperimen Milestone 4
| Bagian notebook | Isi |
|---|---|
| 0. Persiapan | Data, periode bersama, parameter dan fitur dari Milestone 2-3, pemeriksaan keterlacakan |
| 1. Diagnose | Model terbaik, kelemahan, pola kesalahan berulang, kesesuaian representasi |
| 2. Approach | Representasi indeks harian relatif dan PCA pola waktu + skala |
| 3. Compare | Experiment A, A', B, C: metrik internal, metrik domain, 5-fold, leave-one-moda-out |
| 4. Analisis | Jawaban 6 pertanyaan panduan |
| 5. Rekomendasi | Model untuk P12, keterbatasan, rencana Pertemuan 12-14 |

## Eksperimen Milestone 5
| Bagian notebook | Isi |
|---|---|
| 0. Persiapan | Model acuan, definisi kesalahan (penugasan moda-minggu/bulan ke centroid) dan margin keputusan |
| Eksperimen 1 | Error distribution: tingkat salah, margin, kasus terburuk, karakteristik, kapan terjadi |
| Eksperimen 2 | Segmen: cluster, ukuran cluster, tahun, minggu sekolah vs libur sekolah |
| Eksperimen 3 | Sensitivitas ambang margin, jumlah cluster k, keputusan preprocessing |
| Eksperimen 4 | Silhouette analysis k = 3, 4, 5 |
| Eksperimen 5 | Learning curve versi clustering (train/validasi pada hari) |
| Eksperimen 6 | Robustness: inisialisasi, bootstrap, noise harian, noise fitur, per bulan, skenario data bermasalah |
| 7. Sintesis | Di mana, kapan, mengapa model gagal; rencana optimasi P13-14 |

## Eksperimen Milestone 6
| Bagian notebook | Isi |
|---|---|
| 1. Review | Ringkasan M1-M5, jawaban pertanyaan review, daftar periksa validitas |
| 2. Tuning strategy & search space | Baseline, 4 kandidat, Grid Search, Tabel 1 |
| 3. Experimental setup | KFold 5 pada tanggal; fit di hari train, penilaian di hari validasi |
| 4. Tuning results | Tabel 2, hyperparameter paling berpengaruh, pengaruh konfigurasi fitur |
| 5. Multi-model comparison | Tabel 3 (metrik, stabilitas, kompleksitas, waktu, keputusan) |
| 6. Final model selection | Tabel 4, label dan centroid model final |
| 7. Limitations & next steps | Keterbatasan dan rencana M7 |

## Eksperimen Milestone 7
| Bagian notebook | Isi |
|---|---|
| 0. Persiapan | Model final dibaca dari konfigurasi M6 dan dicocokkan otomatis dengan label/centroid M6 |
| 1. Integrasi M1-M6 | Perjalanan proyek dan gambaran data (penumpang harian per moda) |
| 2. Final model evaluation | Silhouette validasi, DB, CH, salah mingguan vs baseline; silhouette dan margin per moda |
| 3. Model interpretation | Profil centroid dalam satuan asli, kontribusi fitur (R², permutation importance eksak, drop-column), pola mingguan dan musiman |
| 4. Error and limitation analysis | Kesalahan mingguan per moda dan kondisi minggu (libur nasional, libur sekolah, biasa), kasus terburuk |
| 5. Robustness | Inisialisasi, bootstrap hari, validasi temporal (fit 2024-2025, uji 2026), ringkasan uji M5 |
| 6. Reproducibility | Determinisme, versi library, seed, MD5 dataset dan hasil M1-M6, instruksi menjalankan ulang |
| 7. Conclusion | Jawaban pertanyaan analisis dan pengembangan berikutnya |
