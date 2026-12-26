# Random State

Seluruh langkah acak memakai seed **42**, sama di semua notebook dan di `src/models.py` (`SEED = 42`).

| Langkah | Pengaturan | Notebook |
|---|---|---|
| Contoh acak data | `df.sample(5, random_state=42)` | 01 |
| Baseline dan kandidat K-Means | `KMeans(n_init=10, random_state=42)` | 04, 05 |
| Gaussian Mixture | `GaussianMixture(random_state=42)` (n_init 10 di M1, 5 di M6) | 05, 07, 08 |
| Pembagian fold | `KFold(n_splits=5, shuffle=True, random_state=42)` pada tanggal unik; pembagian fold sama di M1-M6 | 05, 06, 07, 08 |
| Bootstrap, noise, learning curve | `np.random.default_rng(42)` | 06, 09 |
| Model final | `KMeans(n_clusters=4, init="k-means++", n_init=10, random_state=42)` | 08, 09 |

**Fungsi random state:** membuat urutan bilangan acak (pembagian fold, titik awal centroid, sampel bootstrap) sama setiap kali notebook dijalankan, sehingga hasil dapat diulang persis.

**Bukti:** uji inisialisasi menunjukkan 100 seed berbeda menghasilkan partisi yang sama (Milestone 5 dan 7), dan `reproducibility/cek_reproduksi.py` menunjukkan seluruh file hasil sama ketika semua notebook dijalankan ulang (`reproducibility/log_cek_reproduksi.txt`).
