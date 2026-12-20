# Stok konten Florencia — render GitHub 24/7
Repo publik ini dipakai render massal agar tidak kena batasan jam repo privat.
Workflow `render-stok-terjadwal.yml` berjalan cron 01.00 dan 13.00 WIB (18.00/06.00 UTC) plus dispatch manual per paket gelombang.
Antrean 120 naskah tambahan 30 hari ada di `antrean-gelombang.json`.
Hasil artifact diunduh pengelola, dikumpulkan lokal, di-ZIP per 500 MB, dibackup ke Gudang Kantor terverifikasi md5, lalu ZIP lokal dan artifact GitHub dihapus.
Drama dan motion 500 ditunda.
