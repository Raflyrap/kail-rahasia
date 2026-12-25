# Kail Rahasia

Game mancing 3D online, layar landscape, buat HP dan laptop.

- `game/`: isi game-nya (pulau, ikan, karakter, suara). `game/blender/` pembuat model 3D-nya.
- `online/`: login, save online (`awan.js`), server mabar (`mabar.js`), dan perakit versi rilis. `online/pustaka/` berisi three.js r128 dan Firebase SDK.
- `firestore.rules`: aturan keamanan save. `database.rules.json`: aturan keamanan chat, mic, ruang, dan panel admin.
- `.github/workflows/kirim.yml`: tiap ada perubahan, game dirakit, dites, lalu dikirim ke Firebase.

Rakit sendiri: `python3 online/bangun.py`, hasilnya di `publik/`.

Uji login dan save: `FT=<folder firebase-tools> NM=<node_modules berisi firebase dan rules-unit-testing> bash online/uji/jalan.sh <folder gambar> akun`, ganti `akun` jadi `mabar a` atau `mabar b` buat uji mabar

Hak cipta kode dan aset milik pemilik repo. Suara di `game/suara/` berlisensi CC0, lihat `KREDIT.txt`.
