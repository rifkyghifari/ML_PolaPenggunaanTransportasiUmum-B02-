# Data

| Folder | Isi | Dibuat oleh |
|---|---|---|
| `raw/` | `jumlah-penumpang-angkutan-umum-yang-terlayani-per-hari-komponen-data.xls`, file asli Satu Data Jakarta (tabel HTML). Jangan diubah. | diunduh dari sumber |
| `processed/` | `penumpang_raw.csv`: salinan CSV data mentah | `notebooks/01_data_understanding.ipynb` |
| | `fitur_moda.csv`: fitur per moda Milestone 1 (rata-rata, weekday/weekend, rasio, CV harian) | `notebooks/03_preprocessing.ipynb` |
| `external/` | Kosong. Proyek tidak memakai data eksternal; hari libur dideteksi dari data itu sendiri (Milestone 6). | - |

Sumber dataset: https://satudata.jakarta.go.id/open-data/detail?kategori=dataset&page_url=jumlah-penumpang-angkutan-umum-yang-terlayani-perhari&data_no=1

Deskripsi kolom dan karakteristik data ada di [`docs/dataset_description.md`](../docs/dataset_description.md).
