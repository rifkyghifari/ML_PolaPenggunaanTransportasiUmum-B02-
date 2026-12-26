# Dataset Description

| | |
|---|---|
| **Nama** | Jumlah Penumpang Angkutan Umum yang Terlayani per Hari |
| **Sumber** | Satu Data Jakarta, Pemerintah Provinsi DKI Jakarta |
| **Tautan** | https://satudata.jakarta.go.id/open-data/detail?kategori=dataset&page_url=jumlah-penumpang-angkutan-umum-yang-terlayani-perhari&data_no=1 |
| **File** | `data/raw/jumlah-penumpang-angkutan-umum-yang-terlayani-per-hari-komponen-data.xls` (tabel HTML, dibaca dengan `pd.read_html`) |
| **Ukuran** | 7.061 baris, 4 kolom |
| **Periode** | 1 Januari 2024 - 31 Agustus 2026 |

## Kolom

| Kolom | Tipe | Keterangan |
|---|---|---|
| `periode_data` | bilangan bulat | periode pencatatan (YYYYMM) |
| `tanggal` | tanggal | tanggal layanan |
| `jenis_moda` | kategori | 8 jenis moda angkutan umum |
| `jumlah_penumpang_per_hari` | bilangan bulat | jumlah penumpang yang terlayani pada tanggal tersebut |

## Karakteristik per moda

Angka berasal dari `results/tables/ringkasan_data_per_moda.csv` (setelah nol KRL/KCI 16-17 Desember 2024 dianggap missing).

| Moda | Hari | Rata-rata | Median | Min | Maks | Hari bernilai nol |
|---|---|---|---|---|---|---|
| TransJakarta | 974 | 987.644 | 988.668 | 125.239 | 1.478.815 | 0 |
| KRL | 972 | 958.029 | 990.040 | 390.448 | 2.267.378 | 2 |
| MIKROTRANS | 243 | 511.138 | 562.583 | 149.467 | 631.146 | 0 |
| MRT | 974 | 120.487 | 130.682 | 13.197 | 202.814 | 0 |
| Bus Sekolah | 974 | 24.243 | 35.923 | 0 | 55.983 | 82 |
| KCI Commuter Bandara | 972 | 6.471 | 6.376 | 673 | 23.822 | 2 |
| LRT | 974 | 3.548 | 3.419 | 1.450 | 11.235 | 0 |
| Kapal | 974 | 3.359 | 1.911 | 144 | 21.846 | 0 |

## Kualitas data

- Tidak ada missing value dan tidak ada duplikat (termasuk kombinasi tanggal + moda).
- MIKROTRANS hanya 243 hari karena baru tercatat mulai 1 Januari 2026. Kemungkinan besar sebelumnya dihitung di dalam angka TransJakarta: TransJakarta turun tepat saat MIKROTRANS muncul, dan jumlah keduanya pada Januari-Agustus 2026 (1,19 juta per hari) tidak lebih rendah daripada TransJakarta pada periode yang sama di 2025 (1,08 juta).
- Bus Sekolah bernilai nol pada 82 hari; 74 di antaranya pada Desember-Januari dan Maret-April (sekitar akhir tahun dan Lebaran). Nilai ini dipertahankan karena merupakan pola nyata.
- KRL dan KCI Commuter Bandara bernilai nol pada 16-17 Desember 2024 (hari kerja), dianggap tidak tercatat dan diubah menjadi missing.
- Outlier (lonjakan Kapal saat libur, lonjakan KRL Desember 2025) dan perubahan angka TransJakarta 2026 dipertahankan; pengaruhnya diuji di Milestone 5 dan tidak mengubah hasil clustering.

## Data turunan

| Folder | Isi |
|---|---|
| `data/raw/` | file asli dari Satu Data Jakarta (tidak diubah) |
| `data/processed/` | `penumpang_raw.csv` (salinan CSV data mentah) dan `fitur_moda.csv` (fitur per moda Milestone 1) |
| `data/external/` | kosong; proyek tidak memakai data eksternal (hari libur dideteksi dari data itu sendiri) |
