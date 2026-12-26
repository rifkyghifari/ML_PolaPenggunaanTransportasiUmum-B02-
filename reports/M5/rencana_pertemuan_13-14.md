# Rencana Optimasi Pertemuan 13-14

**Project ID:** B02 · **Judul:** Pengelompokan Pola Penggunaan Transportasi Umum Jakarta Berdasarkan Waktu dan Jenis Layanan Menggunakan Clustering · **Metode:** Clustering · **Kelompok:** 4
**Disusun pada:** Milestone 5 (Pertemuan 12)

Rencana ini memperbarui `milestone-4/rencana_pertemuan_12-14.md` berdasarkan bukti diagnostik Milestone 5. Isi tiap pertemuan tetap disesuaikan dengan panduan resmi yang berlaku.

## Ringkasan diagnosis

| | Temuan |
|---|---|
| Di mana model gagal | Kapal (29,5% minggu masuk cluster lain), Bus Sekolah (7,2%), MRT sebagai anggota batas (margin ≈ 0,38; silhouette 0,39) |
| Kapan | Minggu libur sekolah (tingkat salah 10,5% vs 4,0%), minggu tahun baru, minggu Lebaran, bulan sepi Kapal |
| Mengapa | Fitur rasio weekend/weekday mengasumsikan libur = Sabtu-Minggu; saat libur jatuh di hari kerja, pola rekreasi dan sekolah tampak seperti layanan kecil yang stabil |
| Yang tidak bermasalah | Inisialisasi, ukuran data, noise harian, lonjakan KRL Des 2025, nol KRL/KCI, pencatatan TransJakarta 2026, definisi akhir pekan, statistik ringkasan |
| Underfitting/overfitting | Tidak ditemukan |

## Rencana optimasi

| No | Rencana | Temuan yang mendasari | Ukuran keberhasilan |
|---|---|---|---|
| 1 | Uji fitur sadar hari libur: rasio penumpang hari libur (akhir pekan + hari kerja yang terdeteksi libur) terhadap hari kerja biasa | Kesalahan terjadi saat libur jatuh pada hari kerja | Tingkat salah mingguan Kapal dan Bus Sekolah turun; partisi tetap stabil |
| 2 | Laporkan keanggotaan cluster dengan tingkat keyakinan (margin, probabilitas HDBSCAN); MRT ditandai sebagai anggota batas | Margin MRT ≈ 0,38; MRT pecah pertama pada k = 5 dan noise fitur | Tabel profil akhir memuat kolom keyakinan |
| 3 | Profil musiman Bus Sekolah dan Kapal (masa sekolah vs libur; ramai vs sepi) | Profil cluster beranggota satu hanya mewakili pola tipikal | Rekomendasi operasional per musim |
| 4 | Pertahankan K-Means k = 4 + B1 jika langkah 1 tidak memberi perbaikan yang stabil | Semua uji robustness lolos | Keputusan final tercatat |

## Jadwal

| Pertemuan | Fokus | Kegiatan |
|---|---|---|
| 13 | Optimasi dan finalisasi | Rencana optimasi no. 1-4; tetapkan model akhir dan tafsiran cluster |
| 14 | Laporan akhir | Gabungkan laporan Milestone 1-5 dan hasil Pertemuan 13; siapkan presentasi UAS |
