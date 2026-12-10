# Audio hewan

Letakkan file audio lokal di folder ini. Format yang didukung: MP3 dan WAV.

| Jenis | Nama file konfigurasi |
|---|---|
| Kucing | `kucing.mp3` |
| Anjing | `anjing.mp3` |
| Kelinci | `kelinci.mp3` |
| Burung | `burung.mp3` |
| Ayam | `ayam.mp3` |

Nama file dapat diubah pada `SOUND_CONFIG` di `app.py`. Untuk beberapa suara per
hewan, tambahkan nama file lain ke tuple jenis tersebut, misalnya
`("kucing.mp3", "kucing_2.wav")`. Klip akan diputar bergantian setiap karakter
disentuh. Jika file belum tersedia, aplikasi tetap berjalan dan menampilkan
pemberitahuan saat hewan disentuh.
