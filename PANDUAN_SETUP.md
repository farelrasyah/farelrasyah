# Panduan GitHub Wrapped — Farel

1. Backup repository profil kamu yang sudah ada (`farelrasyah/farelrasyah`).
2. Ekstrak ZIP dan salin isinya ke root repository profil, termasuk folder tersembunyi `.github`. Pastikan repository `farelrasyah` bersifat public dan file `README.md` berada di root. Menimpa README akan mengganti tampilan profil lama.
3. Commit dan push ke branch `main`. Jika default branch kamu bukan `main`, ubah trigger branch dalam `.github/workflows/wrapped.yml`.
4. Pada GitHub, buka Settings > Actions > General, pastikan Actions diizinkan dan workflow memiliki akses tulis ke contents jika pengaturan repository/organisasi membatasinya.
5. Buka Actions > GitHub Wrapped > Run workflow pada branch yang sesuai. Periksa hasil setiap langkah. Workflow akan mengambil data akun `farelrasyah`, membuat kartu, lalu commit otomatis ke branch yang dijalankan. Kartu awal berisi penanda menunggu, bukan statistik palsu.
6. Jika sukses, refresh halaman profil; gambar mungkin perlu waktu karena cache GitHub. Jadwal default setiap hari 03:17 UTC / 10:17 WIB; jadwal GitHub bisa terlambat atau tidak berjalan tepat waktu.

## Data & konfigurasi
- `wrapped/config.json`: username, nama, tagline, tahun dan karier. Tahun `null` mengikuti tahun UTC saat ini, kecuali Januari menggunakan tahun sebelumnya.
- Tanpa token tambahan, data yang bisa dibaca bergantung pada akses `github.token` dan pengaturan privasi akun; jangan menganggap semua aktivitas private pasti tersedia.
- Opsional: secret Actions `WRAPPED_TOKEN` hanya jika ingin mencoba mengambil data private. Jangan tempel token di kode, chat, atau repository. Gunakan akses yang benar-benar diperlukan. Repository private tidak ditampilkan namanya pada Top Repos, tetapi angka agregat dan bahasa yang dihasilkan bisa menjadi publik.
- Kartu statistik mengambil data saat workflow berjalan, bukan secara real time. Top repos adalah repository publik yang tercatat dalam kontribusi commit, bukan daftar pin. Statistik bahasa berupa estimasi berbobot, bukan ukuran produktivitas.
- Beberapa kueri dibatasi hingga 100 repository; angka stars dan bahasa bisa tidak mencakup semua repository.
- Mode demo `npm run demo` memakai angka fiktif untuk desain; jangan publikasikan hasil demo sebagai statistik sebenarnya.

## Lisensi
ZIP sumber tidak menyertakan lisensi utama untuk kode/desain. Pastikan kamu memiliki izin yang diperlukan dari pemilik aslinya untuk menggunakan dan mempublikasikannya. Lisensi font berada di `wrapped/fonts/`.
