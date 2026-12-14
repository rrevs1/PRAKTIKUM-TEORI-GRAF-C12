# PRAKTIKUM-TEORI-GRAF-C12

## Largest Monotonically Increasing Subsequence (LMIS)

### 1. Deskripsi Program

Largest Monotonically Increasing Subsequence (LMIS) merupakan permasalahan untuk mencari subsequence terpanjang dari suatu deret angka yang memiliki urutan nilai meningkat.

Program ini dibuat menggunakan bahasa pemrograman Python dengan pendekatan **Tree (Pohon)** untuk membentuk seluruh kemungkinan subsequence berdasarkan urutan elemen pada deret input.

Terdapat dua mode pencarian yang dapat dipilih:

- **Strict Increasing:** Setiap elemen berikutnya harus memiliki nilai lebih besar dari elemen sebelumnya (`>`).
- **Non-Strict Increasing:** Setiap elemen berikutnya harus memiliki nilai lebih besar atau sama dengan elemen sebelumnya (`>=`).

### 2. Tujuan Program

Tujuan pembuatan program ini adalah:

1. Mengimplementasikan penyelesaian permasalahan Largest Monotonically Increasing Subsequence.
2. Menerapkan struktur data Tree untuk merepresentasikan kemungkinan subsequence.
3. Menentukan subsequence dengan panjang paling maksimum.
4. Menampilkan seluruh kemungkinan subsequence yang memiliki panjang maksimum.
5. Memberikan fleksibilitas kepada pengguna untuk memasukkan deret angka sendiri dan memilih mode pencarian.

### 3. Teknologi yang Digunakan

- **Bahasa Pemrograman:** Python
- **Library:**
  - `re` untuk memisahkan input angka berdasarkan spasi, koma, atau titik koma.
  - `sys` untuk menangani argumen dan proses keluar program.
- **Struktur Data:** Tree (Pohon)
- **Algoritma:** Depth First Search (DFS) dan rekursi untuk membangun serta menelusuri pohon kemungkinan subsequence.

### 4. Cara Kerja Program

1. **Memasukkan Deret Angka**

   Pengguna dapat memilih contoh deret yang sudah tersedia pada program atau memasukkan deret angka sendiri.

   Contoh deret:
   `4, 1, 13, 7, 0, 2, 8, 11, 3`

2. **Memilih Mode Increasing**

   Pengguna memilih salah satu aturan pencarian:
   - Strict Increasing (`>`): Nilai berikutnya harus lebih besar.
   - Non-Strict Increasing (`>=`): Nilai berikutnya boleh sama atau lebih besar.

3. **Membangun Struktur Tree**

   Program membangun pohon dengan menggunakan setiap angka sebagai node. Root berfungsi sebagai titik awal dan setiap node dapat memiliki anak berupa angka berikutnya yang memenuhi aturan increasing.

4. **Menghitung Jumlah Node**

   Program menghitung seluruh node yang terbentuk pada tree untuk mengetahui jumlah kemungkinan yang dihasilkan.

5. **Mencari Jalur Terpanjang**

   Program menggunakan fungsi rekursif untuk menghitung tinggi tree. Tinggi tersebut digunakan untuk menentukan panjang subsequence maksimum.

6. **Mengumpulkan Semua Hasil**

   Program melakukan penelusuran menggunakan Depth First Search (DFS) untuk mengumpulkan seluruh jalur yang memiliki panjang maksimum.

7. **Menampilkan Hasil**

   Program menampilkan struktur tree, panjang LMIS, jumlah subsequence terpanjang, seluruh hasil LMIS, serta jumlah node yang terbentuk.

### 5. Fitur Program

Program LMIS memiliki beberapa fitur utama:

- **Contoh Deret Otomatis:** Menyediakan contoh deret angka sesuai dengan contoh pada slide materi.
- **Input Deret Sendiri:** Pengguna dapat memasukkan deret angka sesuai keinginan.
- **Strict Increasing:** Mencari subsequence dengan nilai yang harus selalu meningkat.
- **Non-Strict Increasing:** Mencari subsequence dengan nilai yang boleh sama atau meningkat.
- **Visualisasi Struktur Tree:** Menampilkan struktur pohon dalam bentuk teks menggunakan cabang dan node.
- **Pencarian Semua LMIS:** Menampilkan seluruh subsequence yang memiliki panjang maksimum.
- **Perhitungan Panjang LMIS:** Menampilkan panjang subsequence terpanjang yang ditemukan.
- **Penghitungan Jumlah Node:** Menampilkan jumlah node pada tree yang terbentuk.
- **Validasi Input:** Memastikan input berupa angka dan membatasi panjang deret agar proses pencarian tetap terkendali.

### 6. Cara Menjalankan Program

#### Persyaratan

Pastikan Python sudah terinstal pada komputer. Program menggunakan library bawaan Python sehingga tidak memerlukan instalasi library tambahan.

#### Menjalankan Program

Jalankan perintah berikut:

```bash
python LMIS.py
```

#### Pilihan Menu

Program menyediakan tiga pilihan menu:

**Menu 1 – Gunakan Contoh Slide**

Menggunakan deret angka yang sudah disediakan:

```text
4, 1, 13, 7, 0, 2, 8, 11, 3
```

**Menu 2 – Masukkan Deret Sendiri**

Pengguna dapat memasukkan deret angka sendiri dengan pemisah spasi atau koma.

Contoh:

```text
5, 2, 8, 3, 9, 4, 10
```

**Menu 0 – Keluar**

Menghentikan program.

Setelah memilih deret, pengguna akan diminta memilih mode Strict atau Non-Strict sebelum proses pencarian dilakukan.

**Contoh Running Program**

![alt text](<images/Screenshot 2026-12-14 194505.png>)


### 7. Struktur Program

Program terdiri dari beberapa fungsi utama yang memiliki tugas masing-masing:

| Fungsi | Kegunaan |
|---|---|
| `Node` | Membuat objek node untuk menyimpan nilai, indeks, dan anak. |
| `bangun_tree()` | Membentuk struktur tree berdasarkan aturan increasing. |
| `hitung_node()` | Menghitung jumlah seluruh node pada tree. |
| `tinggi()` | Menghitung panjang jalur terpanjang dari tree. |
| `semua_path_terpanjang()` | Mengumpulkan seluruh subsequence dengan panjang maksimum. |
| `cetak_tree()` | Menampilkan struktur tree dalam bentuk teks. |
| `baca_deret()` | Membaca dan mengubah input pengguna menjadi deret angka. |
| `proses()` | Menjalankan proses pencarian dan menampilkan hasil. |
| `tanya_mode()` | Meminta pengguna memilih mode Strict atau Non-Strict. |
| `main()` | Menjalankan menu utama program. |

### 8. Validasi dan Batasan Program

Program memiliki beberapa ketentuan dan batasan:

1. Input harus berupa angka, baik bilangan bulat maupun desimal.
2. Deret dapat dipisahkan menggunakan spasi, koma, atau titik koma.
3. Panjang deret yang dimasukkan secara manual dibatasi maksimal 25 elemen.
4. Mode Strict menggunakan aturan nilai berikutnya harus lebih besar dari nilai sebelumnya.
5. Mode Non-Strict menggunakan aturan nilai berikutnya harus lebih besar atau sama dengan nilai sebelumnya.
6. Struktur tree hanya dicetak apabila jumlah node tidak melebihi 60 node agar output tidak terlalu panjang.
7. Jika jumlah node lebih dari 60, program tetap melakukan pencarian hasil tetapi tidak menampilkan struktur tree.

### 9. Output Program

Hasil yang ditampilkan oleh program meliputi:

- Deret angka yang dimasukkan pengguna.
- Mode pencarian yang digunakan.
- Struktur tree apabila jumlah node memenuhi batas tampilan.
- Panjang subsequence terpanjang (LMIS).
- Jumlah LMIS yang ditemukan.
- Daftar seluruh subsequence dengan panjang maksimum.
- Jumlah keseluruhan node pada tree.




## Knight's Tour

### 1. Deskripsi Program

Knight's Tour merupakan sebuah permasalahan pada permainan catur, yaitu bagaimana seekor kuda (knight) dapat mengunjungi seluruh kotak pada papan catur tepat satu kali dengan mengikuti aturan pergerakan kuda.

Program ini dibuat menggunakan bahasa pemrograman Python untuk mencari dan menampilkan rute perjalanan kuda pada papan catur. Program menggunakan algoritma **Backtracking** dengan optimasi pemilihan langkah berdasarkan jumlah kemungkinan gerakan berikutnya (Warnsdorff's Heuristic).

Program menyediakan dua jenis penyelesaian, yaitu:

- **Open Tour:** Kuda mengunjungi seluruh kotak papan tepat satu kali dan dapat mengakhiri perjalanan di kotak mana saja.
- **Closed Tour:** Kuda mengunjungi seluruh kotak papan tepat satu kali dan mengakhiri perjalanan pada attacking square.

### 2. Tujuan Program

1. Menerapkan algoritma pencarian untuk menyelesaikan permasalahan Knight's Tour.
2. Menentukan rute perjalanan kuda agar seluruh kotak papan dapat dikunjungi tepat satu kali.
3. Menampilkan proses pencarian rute melalui visualisasi papan catur dan animasi.
4. Memberikan pilihan mode Open Tour dan Closed Tour.
5. Mempermudah pengguna dalam menentukan ukuran papan dan posisi awal kuda.

### 3. Teknologi yang Digunakan

- **Bahasa Pemrograman:** Python
- **Library:**
  - `random` untuk pengacakan urutan kandidat langkah.
  - `sys` untuk membaca argumen program.
  - `time` untuk menghitung waktu pencarian.
  - `tkinter` untuk membuat antarmuka grafis (GUI).
- **Algoritma:** Backtracking dengan optimasi Warnsdorff's Heuristic.

### 4. Cara Kerja Algoritma

Program menggunakan algoritma Backtracking untuk mencari jalur yang memungkinkan kuda mengunjungi seluruh kotak papan catur.

Tahapan algoritmanya adalah:

1. **Membuat Graf Pergerakan**

   Setiap kotak pada papan catur dianggap sebagai sebuah node. Hubungan antar kotak ditentukan berdasarkan aturan gerakan kuda.

2. **Menentukan Posisi Awal**

   Pengguna menentukan ukuran papan dan kotak awal tempat kuda memulai perjalanan.

3. **Mencari Kandidat Langkah**

   Program mencari semua kotak yang dapat dijangkau dari posisi kuda saat ini dan belum pernah dikunjungi.

4. **Mengurutkan Kandidat Langkah**

   Kandidat langkah diurutkan berdasarkan jumlah kemungkinan gerakan lanjutan yang masih tersedia. Kotak dengan jumlah kemungkinan gerakan paling sedikit diprioritaskan.

5. **Melakukan Backtracking**

   Program mencoba salah satu langkah. Jika langkah tersebut tidak menghasilkan solusi, program akan kembali ke posisi sebelumnya dan mencoba alternatif langkah lainnya.

6. **Memeriksa Solusi**

   Jika seluruh kotak berhasil dikunjungi tepat satu kali, program memeriksa apakah rute memenuhi ketentuan Open Tour atau Closed Tour.

7. **Menampilkan Hasil**

   Rute yang ditemukan ditampilkan dalam bentuk nomor langkah pada papan catur, animasi perjalanan, dan daftar koordinat kotak.

### 5. Fitur Program

Program Knight's Tour memiliki beberapa fitur utama:

- **Pengaturan Ukuran Papan:** Pengguna dapat memilih ukuran papan mulai dari 5×5 hingga 10×10.
- **Pemilihan Posisi Awal:** Posisi awal kuda dapat dipilih dengan mengeklik kotak papan atau memasukkan notasi catur, misalnya `a1`.
- **Open Tour:** Mencari rute yang berakhir di kotak mana saja.
- **Closed Tour:** Mencari rute yang berakhir di attacking square.
- **Cari Tour:** Menjalankan proses pencarian rute secara otomatis.
- **Putar Ulang Animasi:** Menampilkan kembali proses perjalanan kuda dari awal.
- **Tampilkan Semua Langkah:** Menampilkan seluruh jalur yang sudah ditemukan secara langsung.
- **Acak Kotak Awal:** Memilih posisi awal kuda secara acak.
- **Pengaturan Kecepatan Animasi:** Pengguna dapat mengatur jeda animasi dalam milidetik.
- **Tampilkan Nomor Langkah:** Menampilkan atau menyembunyikan angka urutan kunjungan pada papan.
- **Simpan Hasil:** Menyimpan hasil pencarian dalam file berekstensi `.txt`.

### 6. Cara Menjalankan Program

#### Persyaratan

Pastikan Python sudah terinstal pada komputer. Program juga membutuhkan Tkinter untuk menjalankan antarmuka grafis.

#### Menjalankan Mode GUI

Jalankan perintah berikut:

```bash
python knight_tour.py
```

Setelah program terbuka, pengguna dapat memilih ukuran papan, mode perjalanan, dan posisi awal kuda. Klik tombol **Cari Tour** untuk memulai pencarian rute.

**Contoh Running Program**

![alt text](images/KnightsTour_GUI_run.png)


#### Menjalankan Mode Terminal (CLI)

Program juga dapat dijalankan melalui terminal menggunakan perintah:

```bash
python TheKnightsTour.py --cli 8 a1
```

Untuk menjalankan Closed Tour:

```bash
python TheKnightsTour.py --cli 8 a1 tertutup
```

Keterangan:
- `8` merupakan ukuran papan 8×8.
- `a1` merupakan posisi awal kuda.
- `tertutup` digunakan untuk memilih mode Closed Tour.
- Jika parameter mode tidak diberikan, program menggunakan Open Tour.

**Contoh Running Program**

![alt text](images/KnightsTour_CLI_run.png)


### 7. Validasi dan Batasan Program

Program memiliki beberapa ketentuan validasi:

1. Ukuran papan yang didukung adalah 5×5 sampai 10×10.
2. Posisi awal harus berada di dalam papan.
3. Papan dengan ukuran ganjil tidak mendukung Closed Tour.
4. Pada papan berukuran ganjil, Open Tour hanya dapat dimulai dari kotak yang memiliki warna sama dengan sudut papan.
5. Proses pencarian memiliki batas waktu maksimal 15 detik untuk setiap pencarian.
6. Setiap pencarian menggunakan batas percobaan langkah sebanyak 20.000 langkah rekursif per percobaan.

Jika solusi tidak ditemukan dalam batas waktu yang ditentukan, program akan menampilkan pesan bahwa tour tidak ditemukan.

### 8. Output Program

Hasil program berupa:

- Visualisasi papan catur dengan nomor urutan kunjungan.
- Garis yang menunjukkan jalur perpindahan kuda.
- Animasi perjalanan dari kotak awal hingga kotak terakhir.
- Daftar koordinat perjalanan kuda.
- Informasi jenis tour, ukuran papan, posisi awal, dan waktu pencarian.
- File `.txt` yang berisi matriks nomor langkah dan rute perjalanan.

