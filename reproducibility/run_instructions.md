# Run Instructions

## 1. Siapkan environment

Membutuhkan Python 3.10 atau lebih baru.

```bash
git clone https://github.com/rifkyghifari/ML_PolaPenggunaanTransportasiUmum-B02-.git
cd ML_PolaPenggunaanTransportasiUmum-B02-

python -m venv .venv
.venv\Scripts\activate            # Windows
# source .venv/bin/activate       # Mac/Linux
pip install -r requirements.txt
# atau versi persis saat pengujian:
# pip install -r reproducibility/environment.txt
```

## 2. Jalankan notebook berurutan

Buka setiap notebook di VS Code, pilih kernel `.venv`, lalu *Run All*. Urutan wajib karena notebook berikutnya membaca hasil notebook sebelumnya.

| Urutan | Notebook | Milestone | Membaca | Menulis |
|---|---|---|---|---|
| 1 | `notebooks/01_data_understanding.ipynb` | M1 | `data/raw/` | `data/processed/penumpang_raw.csv` |
| 2 | `notebooks/02_eda.ipynb` | M1 | `data/raw/` | - |
| 3 | `notebooks/03_preprocessing.ipynb` | M1 | `data/raw/` | `data/processed/fitur_moda.csv` |
| 4 | `notebooks/04_baseline_model.ipynb` | M1 | `data/raw/` | - |
| 5 | `notebooks/05_candidate_models.ipynb` | M1, M2 | `data/` | `experiments/baseline/`, `experiments/candidate_models/` |
| 6 | `notebooks/06_advanced_experiments.ipynb` | M3, M4, M5 | `data/`, `experiments/candidate_models/` | `experiments/feature_experiments/`, `results/error_analysis/` |
| 7 | `notebooks/07_hyperparameter_tuning.ipynb` | M6 | hasil M1-M5 | `experiments/hyperparameter_tuning/` |
| 8 | `notebooks/08_model_comparison.ipynb` | M6 | `experiments/hyperparameter_tuning/` | `experiments/model_comparison/`, `models/` |
| 9 | `notebooks/09_final_model_evaluation.ipynb` | M7 | `models/`, `experiments/`, `results/` | `results/tables/`, `results/evaluation/`, `results/error_analysis/`, `reproducibility/` |

Setiap notebook dijalankan dengan folder `notebooks/` sebagai direktori kerja (VS Code melakukannya otomatis) dan mengimpor fungsi bersama dari `src/`. Grafik disimpan ke `results/figures/`. Total waktu sekitar 2 menit.

## 3. Periksa reproducibility secara otomatis

```bash
python reproducibility/cek_reproduksi.py
```

Skrip menjalankan seluruh notebook di salinan sementara, lalu membandingkan setiap file hasil dengan file di repository (kolom waktu komputasi dan nomor versi library diabaikan). Hasil yang diharapkan:

```
61 dari 61 file hasil M1-M7 tereproduksi; berkas ringkasan sama: 2 dari 2.
```

Keluaran terakhir tersimpan di `reproducibility/log_cek_reproduksi.txt`.

## 4. Berkas pendukung

| Berkas | Isi |
|---|---|
| `environment.txt` | versi persis library saat pengujian |
| `random_state.md` | seed yang dipakai di setiap langkah acak |
| `experiment_config.json` | konfigurasi seluruh eksperimen M2-M7 (dibuat oleh notebook 09) |
| `lingkungan_dan_reproduksi.json` | versi library, seed, urutan notebook, dan sidik jari MD5 dataset serta hasil M1-M6 (dibuat oleh notebook 09) |
| `cek_reproduksi.py`, `log_cek_reproduksi.txt` | skrip dan hasil pemeriksaan reproducibility |
