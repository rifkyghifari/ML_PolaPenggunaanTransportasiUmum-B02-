# Problem Formulation

**Judul:** Pengelompokan Pola Penggunaan Transportasi Umum Jakarta Berdasarkan Waktu dan Jenis Layanan Menggunakan Clustering

**Topik:** Pola Penggunaan Transportasi Umum Berdasarkan Waktu dan Jenis Layanan

## Masalah

Angkutan umum Jakarta terdiri dari beberapa moda yang melayani kebutuhan berbeda. KRL, MRT, dan TransJakarta dipakai untuk perjalanan kerja dan sekolah, Bus Sekolah hanya beroperasi pada hari sekolah, sedangkan Kapal (Kepulauan Seribu) lebih banyak dipakai untuk wisata. Jumlah penumpang antarmoda berbeda sangat jauh, dari sekitar 3 ribu sampai sekitar 1 juta penumpang per hari, dan pola hari kerja dan akhir pekan juga berbeda.

Belum diketahui secara objektif apakah moda-moda tersebut dapat dikelompokkan berdasarkan pola penggunaannya, dan apakah kelompok itu berkaitan dengan waktu (hari kerja vs akhir pekan) dan jenis layanan.

## Alasan masalah ini penting

1. Pengelompokan yang diturunkan dari data dapat menjadi dasar pengaturan armada dan jadwal, misalnya menambah frekuensi moda komuter pada hari kerja dan armada moda rekreasi saat akhir pekan atau libur panjang.
2. Moda dengan pola serupa dapat dikelola dengan kebijakan yang serupa.
3. Hasil pengelompokan membantu memahami peran setiap moda, bukan hanya dari volume penumpangnya.

## Tujuan

Mengelompokkan jenis moda angkutan umum Jakarta berdasarkan skala penumpang, perbedaan hari kerja dan akhir pekan, serta kestabilan harian, lalu menafsirkan karakteristik setiap kelompok.

## Pertanyaan proyek

1. Bagaimana distribusi dan tren penumpang setiap moda?
2. Apakah pola hari kerja dan akhir pekan berbeda antarmoda?
3. Apakah moda dapat dikelompokkan menjadi cluster yang masuk akal dan dapat ditafsirkan?

## Pendekatan

Unsupervised learning (clustering), karena data tidak memiliki label kelompok. Kualitas cluster dinilai dengan metrik internal (silhouette, Davies-Bouldin, Calinski-Harabasz), kestabilan (ARI antarfold), dan kemampuan model menempatkan data periode lain (minggu, bulan, tahun) ke cluster yang benar.

## Batasan

- Unit analisis adalah jenis moda (8 objek) hasil agregasi data harian.
- Tidak ada label kebenaran, sehingga accuracy, precision, recall, dan F1 tidak dipakai.
- Data hanya mencakup 1 Januari 2024 - 31 Agustus 2026; MIKROTRANS baru tercatat sejak 2026.
