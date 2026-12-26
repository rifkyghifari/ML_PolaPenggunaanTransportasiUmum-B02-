# Rencana Pengembangan Pertemuan 10-14

**Project ID:** B02 · **Judul:** Pengelompokan Pola Penggunaan Transportasi Umum Jakarta Berdasarkan Waktu dan Jenis Layanan Menggunakan Clustering · **Kelas:** IF-B Pagi · **Kelompok:** 4 · **Disusun pada:** Milestone 2

Rencana ini disusun dari keterbatasan Milestone 1 yang belum dikerjakan dan temuan Milestone 2. Isi tiap pertemuan akan disesuaikan dengan panduan resmi milestone yang berlaku pada pertemuan tersebut.

## Posisi saat ini (akhir Milestone 2)

- K-Means k = 4, Agglomerative (Ward dan average), GMM, dan HDBSCAN menghasilkan partisi yang sama (silhouette 0,533; ARI = 1; stabil di 5 fold).
- HDBSCAN menemukan 2 kelompok tanpa diberi k (komuter massal; KCI Bandara + LRT) dan menandai Bus Sekolah serta Kapal sebagai noise.
- K-Means k = 4 tetap menjadi partisi acuan; HDBSCAN menjadi model pembanding utama.

## Rencana

| Pertemuan | Fokus | Kegiatan | Dasar |
|---|---|---|---|
| 10 | Kestabilan terhadap moda | Uji *leave-one-moda-out* (hapus satu moda bergantian) untuk K-Means k = 4 dan HDBSCAN; catat perubahan anggota, noise, dan probabilitas keanggotaan | Hanya 8 moda; uji kestabilan sejauh ini hanya mengubah hari (rencana Milestone 1 no. 1) |
| 11 | Periode dan kualitas data | Bandingkan cluster dari data 2024-2025 dengan data 2026; verifikasi lonjakan KRL Desember 2025 dan nol KRL/KCI Desember 2024 ke sumber data, lalu uji ulang jika perlakuan data berubah | Perubahan pencatatan TransJakarta/MIKROTRANS 2026 belum diuji (rencana Milestone 1 no. 2-3) |
| 12 | Fitur | Uji sensitivitas fitur rasio weekend/weekday secara terpisah; tambahkan fitur musiman (rasio penumpang saat libur sekolah/hari besar terhadap hari biasa), lalu ulangi perbandingan model | Pengaruh rasio belum diuji terpisah; variasi musiman belum tertangkap (rencana Milestone 1 no. 4-5) |
| 13 | Finalisasi model | Tetapkan model akhir dan tafsiran cluster (termasuk status Bus Sekolah dan Kapal: cluster tersendiri atau moda berpola unik) berdasarkan hasil Pertemuan 10-12; rapikan notebook, README, dan struktur repository | Rencana Milestone 1 no. 6 |
| 14 | Laporan akhir | Gabungkan laporan Milestone 1-2 dan hasil Pertemuan 10-13 menjadi laporan Final Project; siapkan bahan presentasi UAS | Rencana Milestone 1 no. 7 |

## Aspek yang diperbaiki atau dieksplorasi

1. Kekokohan hasil terhadap jumlah moda dan periode data.
2. Ketepatan perlakuan data bermasalah (lonjakan KRL, nol KRL/KCI, perubahan pencatatan TransJakarta/MIKROTRANS).
3. Kontribusi setiap fitur dan fitur musiman.
4. Tafsiran akhir Bus Sekolah dan Kapal berdasarkan perbandingan K-Means dan HDBSCAN.
