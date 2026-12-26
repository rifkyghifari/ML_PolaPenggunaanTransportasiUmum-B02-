# Rencana Pengembangan Pertemuan 11-14

**Project ID:** B02 · **Judul:** Pengelompokan Pola Penggunaan Transportasi Umum Jakarta Berdasarkan Waktu dan Jenis Layanan Menggunakan Clustering · **Kelas:** IF-B Pagi · **Kelompok:** 4 · **Disusun pada:** Milestone 3 (Pertemuan 10)

Rencana ini memperbarui `milestone-2/rencana_pertemuan_10-14.md`. Panduan resmi Milestone 3 (Pertemuan 10) berfokus pada fitur, sehingga uji fitur yang semula direncanakan untuk Pertemuan 12 sudah dikerjakan, dan uji *leave-one-moda-out* dipindah ke Pertemuan 11. Isi tiap pertemuan tetap disesuaikan dengan panduan resmi yang berlaku.

## Posisi saat ini (akhir Milestone 3)

- Partisi K-Means k = 4 sama di semua konfigurasi fitur yang diuji (A, B1, B2, B, C, D), juga di 5 fold.
- Konfigurasi fitur terpilih: **B1** = `log_rata_penumpang`, `log_rasio_weekend_weekday`, `cv_harian` (silhouette 0,538 vs 0,533; lebih baik di kelima fold).
- Seleksi fitur menjadi 2 fitur (C, D) mempertahankan partisi K-Means, tetapi membuat HDBSCAN kehilangan salah satu moda unik; tidak dipakai.

## Rencana

| Pertemuan | Fokus | Kegiatan |
|---|---|---|
| 11 | Kestabilan terhadap moda | Uji *leave-one-moda-out* untuk K-Means k = 4 dan HDBSCAN dengan fitur B1 dan A |
| 12 | Periode dan kualitas data | Bandingkan cluster 2024-2025 dengan 2026; verifikasi lonjakan KRL Desember 2025, nol KRL/KCI Desember 2024, dan pencatatan TransJakarta/MIKROTRANS; periksa ulang `cv_bulanan` setelah verifikasi |
| 13 | Finalisasi | Tetapkan model dan konfigurasi fitur akhir (B1 atau A) serta tafsiran Bus Sekolah dan Kapal; rapikan notebook dan repository |
| 14 | Laporan akhir | Gabungkan laporan Milestone 1-3 dan hasil Pertemuan 11-13; siapkan presentasi UAS |

## Aspek yang diperbaiki atau dieksplorasi

1. Apakah keunggulan kecil B1 (+0,005 silhouette) bertahan jika satu moda dihapus atau periode diubah.
2. Pengaruh kualitas data terhadap fitur musiman (`cv_bulanan` TransJakarta 0,09 tanpa 2026 vs 0,20 dengan 2026).
3. Fitur musiman berbasis kalender libur, jika kalender resmi dapat ditambahkan sebagai data pendukung.
