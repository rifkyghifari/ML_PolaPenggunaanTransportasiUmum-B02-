# Rencana Pengembangan Pertemuan 12-14

**Project ID:** B02 · **Judul:** Pengelompokan Pola Penggunaan Transportasi Umum Jakarta Berdasarkan Waktu dan Jenis Layanan Menggunakan Clustering · **Kelas:** IF-B Pagi · **Kelompok:** 4 · **Disusun pada:** Milestone 4 (Pertemuan 11)

Rencana ini memperbarui `milestone-3/rencana_pertemuan_11-14.md`. Uji *leave-one-moda-out* yang direncanakan untuk Pertemuan 11 sudah dikerjakan sebagai bagian dari protokol evaluasi Milestone 4. Isi tiap pertemuan tetap disesuaikan dengan panduan resmi yang berlaku.

## Rekomendasi model untuk P12

| Peran | Model | Representasi |
|---|---|---|
| Kandidat utama | K-Means k = 4 | Fitur B1: `log_rata_penumpang`, `log_rasio_weekend_weekday`, `cv_harian` (periode penuh) |
| Pembanding | HDBSCAN (mcs = 2, ms = 2, eom) | Fitur B1 |
| Pendukung tafsiran | K-Means k = 3 | Deret waktu indeks harian relatif (periode bersama 2026) |

Alasan: silhouette K-Means k = 4 + B1 setara dengan representasi lanjutan (0,550 vs 0,552 pada periode bersama), paling sederhana, dan stabil pada 5-fold serta leave-one-moda-out.

## Rencana

| Pertemuan | Fokus | Kegiatan |
|---|---|---|
| 12 | Evaluasi model kandidat | Evaluasi K-Means k = 4 + B1 (dan HDBSCAN pembanding) sesuai panduan P12; verifikasi data bermasalah (lonjakan KRL Desember 2025, nol KRL/KCI Desember 2024, pencatatan TransJakarta/MIKROTRANS) ke sumber dan uji ulang bila perlakuan data berubah |
| 13 | Finalisasi | Tetapkan model akhir dan tafsiran cluster, termasuk tipologi pola waktu (hari kerja/sekolah/rekreasi) dan catatan bahwa kelompok KCI Bandara-LRT berbasis skala; rapikan notebook dan repository |
| 14 | Laporan akhir | Gabungkan laporan Milestone 1-4 dan hasil Pertemuan 12-13; siapkan presentasi UAS |
