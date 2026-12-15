# **README - Jotoast Data Science** 

Project: ASAH 2026 Capstone - Jotoast

Division: Data Science

Status: In Progress

## **A. MAIN QUEST - Data Science Core**

### **1. Project Overview**

#### **1.1 Deskripsi Proyek**

Proyek ini merupakan capstone ASAH 2026 tim A26-CS037 dengan judul Bantuan Pembuatan Konten Promosi Berbasis AI untuk Memperluas Jangkauan Pelanggan Jotoast. Jotoast adalah UMKM kuliner di sekitar kampus yang menjual toast, rice bowl, dan kopi, dengan mahasiswa sebagai pelanggan utama. Pengguna aplikasi adalah pemilik Jotoast, yaitu Didin dan Alvina.

Tim membangun aplikasi web berbantuan AI untuk membantu pemilik menyiapkan konten promosi di Instagram dan TikTok. Alur utamanya dimulai ketika pemilik memasukkan nama produk atau menu, deskripsi produk, dan tujuan promosi. Sistem mengklasifikasikan kategori konten, lalu menghasilkan 1–2 alternatif konten promosi berupa ide konten, naskah singkat, dan caption. Pemilik dapat meninjau, mengedit, dan menyalin hasil yang dipilih, sementara seluruh hasil tersimpan di riwayat. Publikasi ke media sosial tetap dilakukan pemilik secara manual.

Pengerjaan dibagi ke tiga bidang. Tim Full-stack membangun aplikasi web dan penyimpanan datanya. Tim Gen AI mengembangkan model klasifikasi dan layanan pembuatan konten. Tim Data Science menyiapkan data, analisis, dan hasil prediksi yang menjadi dasar bagi keduanya.

Fitur pendukung yang direncanakan adalah Asisten Jotoast (chat web dan bot Telegram) dari tim Gen AI untuk meminta konten dan bertanya tentang menu, serta dashboard analisis dari tim Data Science yang menampilkan menu potensial, pola penjualan per hari dan jam, kombinasi menu, dan gambaran performa akun TikTok. Fitur-fitur ini dikerjakan setelah alur utama berjalan, sehingga cakupan akhirnya mengikuti kondisi saat fitur dibekukan.

Hasil capstone berupa prototype untuk demonstrasi dan validasi bersama pemilik, beserta kode sumber, dokumentasi, dan catatan hasil pengujian. Peningkatan jangkauan pelanggan atau penjualan belum diklaim tercapai.

#### **1.2 Latar Belakang Proyek**

Proyek ini berangkat dari wawancara dengan pemilik Jotoast pada 22 Oktober 2026. Wawancara menemukan tiga masalah, yaitu kesulitan promosi, pencatatan stok dan transaksi yang masih manual, dan kebutuhan pengaturan hak akses pada aplikasi kasir. Promosi dipilih sebagai fokus karena menjadi prioritas pemilik, sesuai dengan kompetensi tim, dan realistis dikerjakan dalam empat minggu.

Jotoast sudah mencoba beberapa upaya promosi, antara lain lewat Instagram dan TikTok, endorsement di Instagram, dan stan di acara jalan sehat, tetapi promosi masih dirasakan sulit. Pelanggan saat ini masih banyak berasal dari mahasiswa Teknik, sehingga jangkauan ke calon pelanggan lain terbatas. Dampak kendala ini terhadap jumlah pelanggan dan omzet belum dihitung secara spesifik oleh pemilik, sehingga proyek tidak mengklaim hasil tersebut.

Karena itu, proyek difokuskan pada dua hal: mengurangi waktu dan usaha pemilik dalam menyusun konten promosi, dan membantu pemilik menentukan menu serta waktu promosi berdasarkan data. Dashboard dan analisis performa akun TikTok merupakan tambahan dari use case awal. Pelaksanaan dan pemanfaatannya dalam solusi akhir disesuaikan dengan hasil konfirmasi bersama Tim Asah dan pemilik. Uraian permasalahan dari sisi data dibahas pada bagian 3 (Business Understanding).

#### **1.3 Peran Data Science dalam Proyek** 

Tim Data Science menyediakan dasar berbasis data bagi keputusan promosi pemilik dan bagi model AI yang dikembangkan tim Gen AI. Perannya meliputi:

1.  Analisis data usaha. Tim mengolah data transaksi dan menu periode 1 September–31 Oktober 2026 untuk menentukan menu yang layak menjadi fokus konten promosi, memahami pola penjualan per hari dan jam, serta menemukan kombinasi menu yang sering dibeli bersamaan (BQ1–BQ3).

2.  Analisis performa akun TikTok. Tim menganalisis dataset TikTok Overview, yaitu metrik harian akun berupa *video views*, *profile views*, *likes*, *comments*, dan *shares*, untuk melihat tren, lonjakan performa, dan rasio tayangan terhadap interaksi (BQ4). Karena datanya agregat per akun dan per hari, analisis ini tidak mencakup performa tiap video, jenis konten, maupun waktu publikasi. Hasilnya diperlakukan sebagai gambaran umum, bukan kesimpulan pasti.

3.  Penyediaan data untuk model AI. Tim menyepakati format data dengan tim Gen AI, melabeli kategori konten dan intent pesan, melakukan feature engineering, menyusun kamus data, dan membagi data latih dan uji tanpa kebocoran data (data leakage). Bila data dari pemilik belum mencukupi, tim memakai data publik atau sintetis yang diberi label dan sumber yang jelas.

4.  Penyajian dan serah-terima hasil. Tim menyajikan temuan melalui dasbor interaktif, menyerahkan hasil analisis dan prediksi dalam format yang disepakati, lalu mengintegrasikannya ke fitur rekomendasi di aplikasi web bersama tim Full-stack. Ketepatan data dan hasil analisis diperiksa terlebih dahulu sebelum dipakai di solusi akhir.

Batasan peran Data Science:

- Tidak memprediksi peningkatan omzet atau jumlah pelanggan.

- Tidak memantau akun media sosial Jotoast secara otomatis.

- Hanya memakai data yang diberikan atau diizinkan oleh pemilik.

- Temuan berlaku untuk periode dan data yang tersedia, dan tidak digeneralisasi ke kondisi di luar itu.

- Tidak mengidentifikasi performa video individual, jenis konten, atau waktu publikasi paling efektif, karena data TikTok yang tersedia berupa agregat harian akun.

#### **1.4 Ringkasan Peran Data** 

Tabel berikut merangkum data yang digunakan dalam proyek, sumbernya, dan pihak yang memakainya.

| **Data**                                      | **Sumber**                                                                                        | **Dipakai untuk**                                              | **Dipakai oleh**        | **Status**                                                                                                                                          |
|-----------------------------------------------|---------------------------------------------------------------------------------------------------|----------------------------------------------------------------|-------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
| Transaksi penjualan (1 Sep–31 Okt 2026)       | Pemilik Jotoast                                                                                   | Analisis menu, pola hari dan jam, dan pasangan menu (BQ1–BQ3)  | Data Science, dashboard | Tersedia, tanpa identitas pelanggan                                                                                                                 |
| Menu (nama, kategori, HPP, harga jual)        | Pemilik Jotoast                                                                                   | Menerjemahkan menu_id dan menghitung estimasi laba kotor (BQ1) | Data Science, Gen AI    | Tersedia                                                                                                                                            |
| TikTok Overview (365 catatan harian, 6 kolom) | Akun TikTok Jotoast                                                                               | Analisis tren performa dan interaksi akun (BQ4)                | Data Science, dashboard | Tersedia, agregat harian dengan periode pengamatan 23 November 2025–22 November 2026 (terdapat 5 nilai negatif pada Comments yang perlu diperiksa). |
| Contoh konten berlabel                        | Konten Jotoast yang diizinkan pemilik, bila kurang, data publik atau sintetis berlabel buatan tim | Melatih model klasifikasi kategori konten dan intent           | Gen AI                  | \[isi sesuai kondisi\]                                                                                                                              |

Alur data secara garis besar dimulai dari data transaksi dan menu yang melalui tahap pembersihan menjadi tabel bersih beserta kamus data, lalu dianalisis untuk menjawab BQ1-BQ3 dan ditampilkan di dasbor. Data TikTok Overview juga diperiksa dan dibersihkan, lalu dianalisis untuk menjawab BQ4 dan ditampilkan di dasbor. Data berlabel dari tim Data Science diserahkan ke tim Gen AI sebagai bahan latih model klasifikasi.

### 

### **2. Project Objectives**

#### **2.1 Tujuan Analisis Data**

Analisis data bertujuan menyediakan dasar berbasis data bagi pemilik Jotoast dalam menentukan fokus dan waktu promosi, serta menyediakan data yang siap dipakai tim Gen AI dan Full-stack. Secara khusus, tujuannya adalah:

1.  Mengidentifikasi menu yang layak menjadi fokus konten promosi berdasarkan jumlah terjual, omzet, dan estimasi laba kotor (BQ1).

2.  Memahami pola penjualan per hari dan jam, termasuk posisi hari Sabtu dibandingkan hari lainnya (BQ2).

3.  Menemukan kombinasi menu yang sering dibeli bersamaan sebagai inspirasi konten paket promosi (BQ3).

4.  Melakukan analisis tambahan terhadap pola performa dan interaksi akun TikTok Jotoast berdasarkan metrik tayangan dan interaksi harian sebagai bahan evaluasi aktivitas promosi (BQ4).

5.  Menyiapkan data yang bersih, berlabel, dan terdokumentasi dengan kamus data, sehingga dapat dipakai untuk melatih model klasifikasi dan ditampilkan di aplikasi web.

#### **2.2 Manfaat yang Diharapkan untuk Jotoast**

Bagi pemilik, hasil analisis diharapkan membantu dalam hal berikut:

- Memilih menu yang perlu diangkat dalam konten promosi berdasarkan data penjualan, bukan perkiraan semata.

- Menentukan waktu promosi dengan mempertimbangkan pola hari dan jam yang ramai dan sepi.

- Mendapatkan ide paket promosi dari kombinasi menu yang sering dibeli bersamaan.

- Sebagai manfaat tambahan, memberikan gambaran mengenai tren dan lonjakan performa akun TikTok sebagai bahan evaluasi aktivitas promosi.

- Melihat hasil analisis dan rekomendasi dalam satu dasbor yang mudah dibaca.

Untuk tim proyek, hasil analisis, data berlabel, dan model prediksi yang dikembangkan dapat menjadi bahan pendukung bagi model klasifikasi serta fitur rekomendasi di aplikasi web.

### **3. Business Understanding**

#### **3.1 Latar Belakang Permasalahan**

Jotoast merupakan UMKM yang bergerak di bidang kuliner dengan produk berupa toast, rice bowl, dan kopi. Dalam menjalankan usahanya, Jotoast memanfaatkan media sosial, khususnya Instagram dan TikTok, sebagai sarana promosi untuk menjangkau pelanggan.

Berdasarkan hasil diskusi dengan pemilik Jotoast, salah satu permasalahan yang dihadapi adalah kegiatan promosi di media sosial yang belum dilakukan secara rutin dan konsisten. Selain itu, aktivitas penjualan cenderung lebih sepi pada hari Sabtu. Kondisi tersebut menunjukkan perlunya strategi promosi yang lebih terarah agar pemilik dapat menentukan produk yang perlu dipromosikan serta waktu yang tepat untuk melakukan promosi.

Oleh karena itu, analisis Data Science dilakukan dengan memanfaatkan data transaksi dan menu Jotoast untuk memahami pola penjualan serta mengidentifikasi produk yang berpotensi menjadi fokus promosi. Selain itu, analisis performa akun TikTok dilakukan menggunakan dataset TikTok Overview yang berisi metrik tayangan dan interaksi harian. Analisis ini menjadi tambahan untuk memahami performa aktivitas promosi berdasarkan data yang tersedia.

#### **3.2 Identifikasi Kebutuhan Jotoast**

Berdasarkan permasalahan yang telah diidentifikasi, kebutuhan Jotoast dalam aspek Data Science meliputi:

1.  Mengetahui menu yang berpotensi menjadi fokus konten promosi berdasarkan jumlah penjualan, omzet, dan estimasi laba kotor.

2.  Mengetahui pola aktivitas penjualan berdasarkan hari dan jam, khususnya untuk memahami kondisi penjualan pada hari Sabtu.

3.  Mengidentifikasi kombinasi menu yang sering dibeli bersamaan sebagai inspirasi pembuatan konten paket promosi.

4.  Mengetahui pola performa dan interaksi akun TikTok Jotoast berdasarkan metrik tayangan dan interaksi dalam periode pengamatan.

Hasil analisis diharapkan dapat memberikan informasi dan rekomendasi berbasis data yang membantu pemilik Jotoast dalam menentukan fokus serta strategi konten promosi.

#### **3.3 Business Questions**

Analisis Data Science dalam proyek ini dirancang untuk menjawab tiga pertanyaan inti menggunakan data transaksi dan menu Jotoast periode 1 September–31 Oktober 2026, serta satu pertanyaan tambahan yang bergantung pada ketersediaan data media sosial.

**BQ1. Menu mana yang paling potensial menjadi fokus konten promosi berdasarkan jumlah terjual, omzet, dan estimasi laba kotor?**

- **Alasan:** Jotoast perlu mengetahui menu yang layak diangkat dalam konten promosi agar kegiatan promosi dapat lebih terarah.

- **Data:** Data transaksi dan menu.

- **Metode:** Agregasi penjualan, perhitungan estimasi laba kotor, dan pemeringkatan menu.

**BQ2. Bagaimana pola aktivitas penjualan Jotoast berdasarkan hari dan jam selama periode pengamatan, serta bagaimana perbandingan aktivitas penjualan pada hari Sabtu dengan hari lainnya?**

- **Alasan:** Pemilik menyebut usaha cenderung sepi pada hari Sabtu. Analisis ini diperlukan untuk memahami pola waktu ramai dan sepi sebagai bahan pertimbangan dalam menentukan waktu promosi.

- **Data:** Tanggal, jam, ID transaksi, dan total transaksi dari transaksi_level.csv.

- **Metode:** Agregasi jumlah transaksi dan omzet berdasarkan hari dan jam, serta perbandingan aktivitas penjualan pada hari Sabtu dengan hari lainnya. Rata-rata harian dihitung berdasarkan tanggal yang memiliki catatan transaksi.

**BQ3. Menu apa yang paling sering dibeli bersamaan dalam satu transaksi dan berpotensi menjadi inspirasi konten paket promosi?**

- **Alasan:** Kombinasi menu yang sering dibeli bersamaan dapat dimanfaatkan sebagai ide konten paket promosi.

- **Data:** ID transaksi dan menu.

- **Metode:** Analisis pasangan menu sederhana (*market basket analysis*).

### **BQ4 (Tambahan) Bagaimana pola performa dan interaksi akun TikTok Jotoast berdasarkan metrik tayangan dan interaksi dalam periode pengamatan?**

- **Alasan:** Analisis ini dilakukan untuk memahami pola performa akun TikTok Jotoast berdasarkan metrik tayangan dan interaksi sebagai bahan evaluasi aktivitas promosi serta pertimbangan dalam menyusun strategi promosi berikutnya.

- **Data:** Dataset TikTok Overview yang mencakup tanggal, Video Views, Profile Views, Likes, Comments, dan Shares. Dataset terdiri dari 365 catatan harian dengan periode pengamatan 23 November 2025 sampai 22 November 2026.

- **Metode:** Analisis tren metrik berdasarkan tanggal pencatatan, analisis performa berdasarkan bulan dan hari dalam seminggu, identifikasi lonjakan performa, serta analisis rasio tayangan dan interaksi berdasarkan metrik yang tersedia.

### **4. Dataset Description**

Bagian ini menjelaskan dataset yang digunakan dalam proyek Data Science Jotoast, mulai dari sumber dan periode perolehan data, cakupan data, hingga struktur dan isi setiap dataset. Penjelasan ini bertujuan memberikan gambaran mengenai data yang digunakan sebagai dasar analisis penjualan serta performa akun media sosial, sekaligus mendokumentasikan informasi dataset agar lebih mudah dipahami dan digunakan pada tahap pengolahan data selanjutnya.

#### **4.1 Sumber dan Perolehan Data**

Dataset yang digunakan dalam analisis Data Science proyek Jotoast terdiri dari data menu, data detail transaksi penjualan, dan data performa akun TikTok. Data menu dan transaksi diperoleh dari pemilik usaha Jotoast, sedangkan data performa TikTok tersedia dalam dataset TikTok Overview.

Data menu dan transaksi mencakup periode 1 September–31 Oktober 2026. Sementara itu, dataset TikTok Overview berisi catatan harian metrik performa akun TikTok. Meskipun kolom tanggal pada dataset tersebut hanya mencantumkan tanggal dan bulan tanpa informasi tahun, berdasarkan verifikasi langsung pada akun TikTok Jotoast, periode pengamatan dataset dikonfirmasi berlangsung dari 23 November 2025 sampai 22 November 2026.

Dataset awal disimpan dalam format CSV pada folder 01_Data_Raw, dengan nama file sebagai berikut:

1.  **menu.csv**: berisi informasi menu Jotoast, seperti ID menu, nama kategori, nama menu, harga pokok penjualan (HPP), harga jual, dan status menu.

2.  **detail_transaksi.csv**: berisi catatan transaksi penjualan, meliputi ID transaksi, tanggal, jam, ID menu, jumlah pembelian, harga saat transaksi, subtotal, total pembayaran, metode pembayaran, dan status transaksi.

3.  **Overview.csv:** berisi catatan harian performa akun TikTok, meliputi jumlah tayangan video, kunjungan profil, likes, comments, dan shares.

Data menu dan transaksi digunakan sebagai sumber utama untuk melakukan analisis penjualan, mulai dari identifikasi menu potensial, pola aktivitas penjualan berdasarkan hari dan jam, hingga kombinasi menu yang sering dibeli bersamaan. Sementara itu, dataset TikTok Overview digunakan untuk menganalisis pola performa dan interaksi audiens pada akun TikTok Jotoast berdasarkan metrik yang tersedia.

#### **4.2 Cakupan Dataset**

Dataset menu dan transaksi mencakup aktivitas penjualan Jotoast selama dua bulan, yaitu 1 September–31 Oktober 2026. Berdasarkan pemeriksaan awal, diperoleh cakupan data sebagai berikut:

- **Data menu:** terdiri dari 52 baris dan 6 kolom yang mencakup informasi menu dari beberapa kategori.

- **Data transaksi:** terdiri dari 4.520 baris dan 12 kolom. Setiap baris merepresentasikan detail item dalam transaksi, sehingga satu transaksi dapat memiliki lebih dari satu baris.

- **Jumlah transaksi unik:** terdapat 3.460 ID transaksi selama periode pengamatan.

- **Periode pengamatan:** mencakup 61 hari kalender, dengan catatan transaksi tersedia pada 56 tanggal.

Pada dataset transaksi ditemukan tiga baris yang tidak memiliki informasi menu_id, qty, harga_saat_transaksi, dan subtotal. Ketiga baris tersebut tetap memiliki informasi transaksi berupa ID transaksi, tanggal, jam, total pembayaran, metode pembayaran, dan status transaksi. Data ini dipisahkan untuk pemeriksaan lebih lanjut dan tetap dipertahankan dalam analisis pola penjualan berdasarkan hari dan jam.

Selain data penjualan, dataset TikTok Overview memiliki cakupan sebagai berikut:

- **Data TikTok Overview :** terdiri dari 365 baris dan 6 kolom. Setiap baris merepresentasikan catatan metrik performa akun TikTok pada satu tanggal.

- **Periode pengamatan:** mencakup 23 November 2025 sampai 22 November 2026.

- **Jumlah tanggal unik:** terdapat 365 tanggal pencatatan.

- **Kelengkapan data:** tidak ditemukan nilai kosong maupun baris duplikat pada pemeriksaan awal.

- **Catatan kualitas data:** ditemukan lima nilai negatif pada kolom Comments yang perlu diperiksa lebih lanjut pada tahap Data Preparation.

- **Format tanggal:** kolom Date pada dataset mentah hanya mencantumkan tanggal dan bulan tanpa informasi tahun. Informasi tahun diperoleh melalui verifikasi langsung pada akun TikTok Jotoast.

Perlu diperhatikan bahwa dataset TikTok Overview merupakan data agregat pada tingkat akun dan harian, bukan data performa untuk setiap video secara individual. Oleh karena itu, dataset ini dapat digunakan untuk mengamati perubahan metrik performa akun dari waktu ke waktu, tetapi tidak dapat digunakan untuk mengidentifikasi performa masing-masing video secara langsung.

#### **4.3 Deskripsi Dataset**

Secara umum, dataset yang digunakan dalam proyek Data Science Jotoast terdiri dari tiga dataset utama, yaitu dataset menu, dataset detail transaksi, dan dataset TikTok Overview.

**1. Dataset Menu**

Dataset menu berisi informasi mengenai produk yang dijual oleh Jotoast. Dataset ini memiliki 52 baris dengan 6 kolom. Berdasarkan kategorinya, menu terdiri dari:

- Toast: 22 menu.

- Rice Bowl: 21 menu.

- Coffee: 6 menu.

- Topping: 3 menu.

Kolom-kolom pada dataset menu meliputi:

| **Kolom**     | **Deskripsi**                                          |
|---------------|--------------------------------------------------------|
| id            | ID unik untuk setiap menu.                             |
| nama_kategori | Kategori menu.                                         |
| nama_menu     | Nama produk atau menu.                                 |
| hpp           | Harga pokok penjualan setiap menu.                     |
| harga_jual    | Harga jual menu kepada pelanggan.                      |
| status        | Status ketersediaan menu, seperti aktif atau nonaktif. |

**2. Dataset Detail Transaksi**

Dataset detail transaksi berisi catatan penjualan Jotoast dengan total 4.520 baris dan 12 kolom. Setiap baris merepresentasikan satu item dalam transaksi, sehingga satu ID transaksi dapat memiliki beberapa baris apabila pelanggan membeli lebih dari satu menu.

Kolom-kolom pada dataset detail transaksi meliputi:

| **Kolom**            | **Deskripsi**                                                               |
|----------------------|-----------------------------------------------------------------------------|
| id_transaksi         | ID unik untuk setiap transaksi.                                             |
| tanggal              | Tanggal transaksi dilakukan.                                                |
| jam                  | Waktu transaksi dilakukan.                                                  |
| menu_id              | ID menu yang dibeli, terhubung dengan kolom id pada dataset menu.           |
| qty                  | Jumlah item yang dibeli dalam satu baris transaksi.                         |
| harga_saat_transaksi | Harga menu pada saat transaksi dilakukan.                                   |
| subtotal             | Nilai penjualan item berdasarkan jumlah pembelian dan harga saat transaksi. |
| total                | Total pembayaran dalam satu transaksi.                                      |
| pembayaran           | Jumlah uang yang dibayarkan pelanggan.                                      |
| kembalian            | Jumlah uang kembalian kepada pelanggan.                                     |
| nama_metode_bayar    | Metode pembayaran yang digunakan, seperti Cash atau QRIS.                   |
| status               | Status transaksi, seperti completed.                                        |

Kedua dataset saling terhubung melalui ID menu, yaitu kolom id pada dataset menu dan menu_id pada dataset detail transaksi. Hubungan tersebut digunakan untuk memperoleh informasi nama dan kategori menu dalam analisis penjualan.

**3. Dataset TikTok Overview**

Dataset TikTok Overview berisi catatan harian mengenai performa dan interaksi audiens pada akun TikTok Jotoast. Dataset ini memiliki 365 baris dan 6 kolom. Data yang tersedia merupakan metrik agregat akun berdasarkan tanggal pencatatan, bukan rincian performa setiap video.

Kolom-kolom pada dataset TikTok Overview meliputi:

| **Kolom**     | **Deskripsi**                                                                                                                                                                                      |
|---------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Date          | Tanggal dan bulan pencatatan metrik performa akun TikTok. Tahun tidak tercantum pada dataset mentah, tetapi periode pengamatan telah diverifikasi, yaitu 23 November 2025 sampai 22 November 2026. |
| Video Views   | Jumlah tayangan video yang tercatat pada tanggal tersebut.                                                                                                                                         |
| Profile Views | Jumlah kunjungan profil akun yang tercatat pada tanggal tersebut.                                                                                                                                  |
| Likes         | Jumlah likes yang tercatat pada tanggal tersebut.                                                                                                                                                  |
| Comments      | Jumlah komentar yang tercatat pada tanggal tersebut.                                                                                                                                               |
| Shares        | Jumlah shares atau pembagian video yang tercatat pada tanggal tersebut.                                                                                                                            |

Dataset ini digunakan untuk mengamati pola perubahan tayangan video, kunjungan profil, serta interaksi audiens yang meliputi likes, comments, dan shares. Hasil analisis diharapkan dapat memberikan gambaran mengenai performa akun TikTok Jotoast selama periode pengamatan sebagai bahan evaluasi aktivitas promosi.

Namun, karena data yang tersedia merupakan agregat harian, analisis tidak mencakup perbandingan performa antarvideo, identifikasi jenis konten dengan interaksi tertinggi, maupun penentuan waktu publikasi video yang paling efektif.

#### **4.4 Data Dummy dan Data Publik**

Analisis penjualan pada BQ1, BQ2, dan BQ3 menggunakan data menu dan transaksi yang diperoleh langsung dari pemilik Jotoast. Dengan demikian, analisis tersebut tidak menggunakan data dummy maupun data publik sebagai pengganti data transaksi usaha.

Sementara itu, analisis tambahan pada BQ4 menggunakan dataset TikTok Overview yang berisi metrik performa akun TikTok Jotoast. Dataset ini digunakan sesuai dengan informasi yang tersedia dan tidak digantikan dengan data dummy atau data publik.

Data dummy atau data publik belum digunakan sebagai pengganti dataset utama dalam proses analisis pada tahap ini. Apabila pada pengembangan selanjutnya diperlukan data tambahan untuk kebutuhan model AI, penggunaannya akan disesuaikan dengan kebutuhan proyek serta disertai keterangan mengenai sumber dan status data tersebut.

#### **4.5 Data Dictionary**

Data Dictionary atau kamus data digunakan sebagai dokumentasi struktur dataset, tipe data, deskripsi setiap kolom, dan keterangan tambahan untuk membantu proses pemahaman serta pengolahan data.

Kamus data proyek ini disusun dalam file **Data_Dictionary_Jotoast.xlsx**, yang terdiri dari lima sheet:

- panduan: petunjuk penggunaan, daftar file mentah dan hasil preparation, serta catatan penanganan data.

- detail_transaksi: dokumentasi kolom pada dataset transaksi penjualan, termasuk kolom turunan.

- menu: dokumentasi kolom pada dataset menu.

- tiktok_overview: dokumentasi kolom pada dataset performa akun TikTok, termasuk kolom turunan.

- transaksi_level: dokumentasi kolom pada dataset satu baris per transaksi.

Kamus data telah diperbarui setelah Data Preparation. Setiap kolom diberi keterangan asal (asli atau turunan), dan kolom turunan dilengkapi rumus singkat. Alasan dan keputusan penanganannya dijelaskan pada bagian 6.

### **5. Data Understanding**

Data Understanding merupakan tahap untuk memahami karakteristik dan kondisi awal dataset sebelum dilakukan proses Data Preparation. Pada tahap ini, dilakukan pemeriksaan terhadap struktur data, tipe data, nilai kosong (*missing values*), duplikasi, serta kualitas dan konsistensi data. Pemeriksaan dilakukan menggunakan Python dengan library Pandas untuk mengetahui kondisi dataset menu, transaksi, dan TikTok Overview Jotoast serta mengidentifikasi hal-hal yang perlu diperhatikan sebelum data diolah lebih lanjut.

#### **5.1 Pemeriksaan Struktur Data**

Pemeriksaan struktur data dilakukan untuk mengetahui jumlah baris, jumlah kolom, nama kolom, serta gambaran isi dari masing-masing dataset. Berdasarkan hasil pemeriksaan, diperoleh informasi sebagai berikut:

- **Dataset menu:** terdiri dari 52 baris dan 6 kolom.

- **Dataset detail transaksi:** terdiri dari 4.520 baris dan 12 kolom.

- **Dataset TikTok Overview:** terdiri dari 365 baris dan 6 kolom.

Setiap baris pada dataset menu merepresentasikan satu menu, sedangkan setiap baris pada dataset detail transaksi merepresentasikan satu item yang dibeli dalam transaksi. Satu ID transaksi dapat memiliki lebih dari satu baris apabila pelanggan membeli beberapa menu.

Sementara itu, setiap baris pada dataset TikTok Overview merepresentasikan catatan metrik performa akun TikTok pada satu tanggal, yang meliputi jumlah tayangan video, kunjungan profil, likes, comments, dan shares.

Pemeriksaan juga dilakukan dengan menampilkan lima baris pertama dari masing-masing dataset untuk melihat contoh data dan memahami informasi yang tersedia pada setiap kolom.

#### **5.2 Pemeriksaan Tipe Data**

Pemeriksaan tipe data dilakukan untuk mengetahui jenis data pada setiap kolom dan memastikan kesesuaiannya dengan informasi yang disimpan.

Pada dataset menu, terdapat tiga kolom bertipe numerik (int64), yaitu id, hpp, dan harga_jual, serta tiga kolom bertipe teks (object), yaitu nama_kategori, nama_menu, dan status.

Sementara itu, dataset detail transaksi memiliki tipe data sebagai berikut:

- **Object:** id_transaksi, tanggal, jam, nama_metode_bayar, dan status.

- **Float64:** menu_id, qty, harga_saat_transaksi, dan subtotal.

- **Int64:** total, pembayaran, dan kembalian.

Kolom tanggal dan jam masih terbaca sebagai tipe data teks (object). Selain itu, kolom menu_id dan qty terbaca sebagai float64 karena terdapat nilai kosong pada beberapa baris. Penyesuaian tipe data dilakukan pada tahap Data Preparation sesuai kebutuhan pengolahan.

Pada dataset TikTok Overview, tipe data yang diperoleh adalah sebagai berikut:

- **Object:** Date.

- **Int64:** Video Views, Profile Views, Likes, Comments, dan Shares.

Kolom Date pada dataset mentah masih terbaca sebagai tipe data object karena hanya mencantumkan tanggal dan bulan tanpa tahun. Setelah periode pengamatan diverifikasi, kolom Date dikonversi menjadi tipe data datetime pada tahap Data Preparation agar dapat digunakan dalam analisis berdasarkan periode waktu.

#### **5.3 Pemeriksaan Missing Values**

Pemeriksaan *missing values* dilakukan untuk mengetahui jumlah nilai kosong pada setiap kolom dalam dataset.

Hasil pemeriksaan menunjukkan bahwa dataset menu tidak memiliki nilai kosong. Namun, pada dataset detail transaksi ditemukan tiga baris yang memiliki nilai kosong pada empat kolom, yaitu menu_id, qty, harga_saat_transaksi, dan subtotal.

Ketiga baris tersebut berasal dari transaksi TRN06433, TRN06924, dan TRN07470. Meskipun detail itemnya kosong, informasi ID transaksi, tanggal, jam, total pembayaran, metode pembayaran, dan status transaksi masih tersedia.

Temuan ini menjadi perhatian pada tahap Data Preparation. Ketiga baris tidak diisi menggunakan perkiraan karena detail menu dan jumlah pembelian tidak dapat dipastikan dari data yang tersedia.

Sementara itu, hasil pemeriksaan pada dataset TikTok Overview menunjukkan bahwa seluruh enam kolom tidak memiliki nilai kosong. Dengan demikian, seluruh 365 baris data memiliki nilai pada setiap kolom yang tersedia.

#### **5.4 Pemeriksaan Duplikasi**

Pemeriksaan duplikasi dilakukan menggunakan fungsi duplicated() pada Pandas untuk mengetahui apakah terdapat baris data yang tercatat lebih dari satu kali.

Berdasarkan hasil pemeriksaan, tidak ditemukan baris duplikat pada dataset menu maupun dataset detail transaksi. Hasil pemeriksaan pada dataset TikTok Overview juga menunjukkan tidak adanya baris duplikat.

Dengan demikian, tidak diperlukan penghapusan data berdasarkan hasil pemeriksaan duplikasi pada ketiga dataset.

#### **5.5 Pemeriksaan Kualitas dan Konsistensi Data**

Pemeriksaan kualitas dan konsistensi dilakukan untuk mengetahui kesesuaian hubungan antar kolom serta memastikan nilai pada dataset dapat digunakan untuk analisis lebih lanjut. Pemeriksaan meliputi beberapa hal berikut:

1.  **Jumlah transaksi unik:** ditemukan 3.460 ID transaksi, dengan 860 transaksi memiliki lebih dari satu baris item. Jumlah 860 transaksi tersebut dihitung berdasarkan data transaksi awal dengan melihat ID transaksi yang memiliki lebih dari satu baris item, tanpa mengeluarkan baris item bulk.

2.  **Kesesuaian ID menu:** seluruh menu_id pada transaksi dengan detail item lengkap ditemukan pada dataset menu.

3.  **Kesesuaian subtotal:** tidak ditemukan perbedaan antara nilai subtotal dan hasil perkalian qty dengan harga_saat_transaksi pada baris dengan detail lengkap.

4.  **Kesesuaian harga:** seluruh harga saat transaksi sesuai dengan harga_jual pada dataset menu.

5.  **Kesesuaian total transaksi:** terdapat tiga transaksi yang totalnya tidak dapat divalidasi karena tidak memiliki detail item. Pada transaksi dengan detail lengkap, tidak ditemukan ketidaksesuaian antara total transaksi dan penjumlahan subtotal.

6.  **Status transaksi:** seluruh transaksi memiliki status completed, sehingga tidak ditemukan transaksi batal yang perlu dikeluarkan berdasarkan status.

7.  **Pemeriksaan quantity:** ditemukan tiga baris dengan jumlah pembelian minimal 15 item, yaitu satu baris dengan quantity 22 pada TRN06099 dan dua baris dengan quantity 15 pada TRN09369. Data tersebut tetap dipertahankan karena masih memungkinkan merupakan pembelian dalam jumlah besar yang valid.

8.  **Pemeriksaan urutan ID transaksi:** pemeriksaan rentang nomor ID transaksi menunjukkan terdapat 113 nomor yang tidak ditemukan dalam rentang TRN05891 hingga TRN09463. Temuan ini dicatat sebagai informasi tambahan dan tidak langsung dianggap sebagai kehilangan data karena pola penomoran transaksi belum dapat dipastikan.

Selain itu, pemeriksaan periode transaksi menunjukkan bahwa data mencakup tanggal 1 September hingga 31 Oktober 2026, dengan 56 tanggal yang memiliki catatan transaksi dari total 61 hari kalender.

Berdasarkan hasil pemeriksaan tersebut, sebagian besar data memiliki struktur dan hubungan antar kolom yang konsisten. Namun, terdapat tiga transaksi dengan detail item yang tidak lengkap, beberapa baris dengan quantity relatif besar, serta nomor ID transaksi yang tidak ditemukan dalam rentang penomoran. Hal-hal tersebut perlu diperhatikan dalam proses Data Preparation.

#### **5.6 Pemeriksaan Statistik Deskriptif dan Kualitas Data TikTok Overview**

Statistik deskriptif digunakan untuk memperoleh gambaran umum mengenai distribusi nilai pada setiap metrik numerik, seperti Video Views, Profile Views, Likes, Comments, dan Shares.

Berdasarkan hasil pemeriksaan menggunakan fungsi describe(), diperoleh ringkasan statistik sebagai berikut:

| **Metrik**    | **Rata-rata (Mean)** | **Median** | **Minimum** | **Maksimum** |
|---------------|----------------------|------------|-------------|--------------|
| Video Views   | 314,47               | 145        | 2           | 7.030        |
| Profile Views | 11,69                | 6          | 0           | 346          |
| Likes         | 6,59                 | 2          | 0           | 178          |
| Comments      | 0,26                 | 0          | -9          | 8            |
| Shares        | 1,74                 | 1          | 0           | 51           |

Berdasarkan hasil pemeriksaan kualitas data, ditemukan beberapa hal yang perlu diperhatikan:

1.  **Pemeriksaan nilai negatif:** ditemukan lima nilai negatif pada kolom Comments. Sementara itu, kolom Video Views, Profile Views, Likes, dan Shares tidak memiliki nilai negatif.

2.  **Pemeriksaan tanggal:** kolom Date memiliki 365 tanggal unik yang mencakup periode pengamatan 23 November 2025 sampai 22 November 2026. Informasi tahun pada dataset mentah diperoleh melalui verifikasi langsung pada akun TikTok Jotoast.

3.  **Pemeriksaan distribusi metrik:** terdapat perbedaan antara nilai rata-rata dan median pada beberapa metrik, terutama Video Views, Profile Views, dan Likes. Selain itu, nilai maksimum pada metrik tersebut cukup jauh lebih tinggi dibandingkan nilai mediannya. Hal ini menunjukkan adanya variasi jumlah tayangan dan interaksi yang cukup besar antarcatatan harian.

4.  **Pemeriksaan cakupan data:** seluruh metrik yang tersedia merupakan data agregat performa akun berdasarkan catatan harian, bukan data performa setiap video secara individual.

Temuan lima nilai negatif pada kolom Comments menjadi perhatian utama dalam proses Data Preparation. Nilai tersebut tidak langsung dihapus atau diubah sebelum dilakukan pemeriksaan lebih lanjut terhadap karakteristik dan sumber datanya.

#### **5.7 Kesimpulan Data Understanding**

Berdasarkan hasil pemeriksaan terhadap ketiga dataset, diperoleh gambaran mengenai struktur, kelengkapan, tipe data, serta kualitas awal data yang akan digunakan dalam proyek Data Science Jotoast.

Dataset menu memiliki 52 baris dan 6 kolom, sedangkan dataset detail transaksi memiliki 4.520 baris dan 12 kolom. Kedua dataset memiliki struktur yang dapat digunakan untuk analisis penjualan, meskipun masih terdapat tiga baris transaksi dengan detail item yang tidak lengkap. Selain itu, terdapat beberapa hal yang perlu diperhatikan, seperti pemeriksaan quantity dalam jumlah besar dan nomor ID transaksi yang tidak ditemukan dalam rentang penomoran.

Sementara itu, dataset TikTok Overview terdiri dari 365 baris dan 6 kolom yang berisi catatan harian metrik performa akun TikTok selama periode 23 November 2025 sampai 22 November 2026. Tidak ditemukan nilai kosong maupun baris duplikat, tetapi terdapat lima nilai negatif pada kolom Comments yang perlu diperiksa lebih lanjut. Informasi tahun pada kolom Date yang tidak tercantum dalam dataset mentah telah diverifikasi melalui akun TikTok Jotoast, sehingga data dapat digunakan untuk analisis berdasarkan periode waktu.

Secara keseluruhan, hasil Data Understanding menjadi dasar untuk menentukan langkah Data Preparation pada masing-masing dataset. Proses selanjutnya akan difokuskan pada penanganan data yang tidak lengkap, pemeriksaan nilai yang tidak wajar, penyesuaian tipe data apabila diperlukan, serta memastikan setiap dataset siap digunakan untuk tahap analisis berikutnya.

### **6. Data Preparation**

Data Preparation merupakan tahap pengolahan awal yang dilakukan untuk memastikan dataset transaksi, menu, dan TikTok Overview Jotoast memiliki kualitas yang memadai sebelum digunakan dalam proses analisis lebih lanjut. Tahap ini dilakukan menggunakan Python dengan library Pandas di Google Colab.

#### **6.1 Persiapan Data**

Dataset yang digunakan terdiri dari tiga file, yaitu menu.csv, detail_transaksi.csv, dan Overview.csv. Dataset menu memiliki 52 baris dan 6 kolom, dataset transaksi memiliki 4.520 baris dan 12 kolom, dan dataset TikTok Overview memiliki 365 baris dan 6 kolom.

Sebelum dilakukan pembersihan, ketiga dataset disalin terlebih dahulu menggunakan metode copy agar data mentah tetap terjaga dan tidak mengalami perubahan selama proses preparation.

#### **6.2 Penanganan Missing Value**

Berdasarkan hasil pemeriksaan, dataset menu tidak memiliki missing value. Namun, ditemukan 3 baris pada dataset transaksi yang memiliki nilai kosong pada empat kolom, yaitu menu_id, qty, harga_saat_transaksi, dan subtotal.

Ketiga baris tersebut masih memiliki informasi berupa ID transaksi, tanggal, jam, total pembayaran, metode pembayaran, dan status transaksi. Oleh karena itu, nilai yang hilang tidak diisi menggunakan perkiraan karena informasi detail menu dan jumlah pembelian tidak dapat dipastikan dari dataset yang tersedia.

Sebagai penanganan, data transaksi dipisahkan menjadi dua kelompok, yaitu 4.517 baris item dengan detail lengkap dan 3 baris transaksi yang memerlukan pemeriksaan lebih lanjut. Ketiga baris tersebut disimpan dalam file terpisah dan tidak dihapus secara permanen. Ketiganya tidak digunakan pada analisis menu (BQ1 dan BQ3), tetapi tetap disertakan pada analisis pola waktu (BQ2) karena tanggal, jam, dan total transaksinya lengkap.

#### **6.3 Pemeriksaan Duplikat**

Pemeriksaan duplikasi dilakukan pada dataset menu dan transaksi menggunakan fungsi duplicated() dari Pandas. Hasil pemeriksaan menunjukkan tidak ditemukan baris duplikat pada kedua dataset. Dengan demikian, tidak diperlukan penghapusan data berdasarkan duplikasi.

#### **6.4 Validasi Konsistensi Data**

Validasi dilakukan untuk memastikan hubungan antar kolom pada dataset transaksi tetap konsisten. Pemeriksaan mencakup kesesuaian nilai subtotal dengan hasil perkalian quantity dan harga saat transaksi, serta kesesuaian ID menu pada transaksi dengan ID yang tersedia pada dataset menu.

Pada transaksi dengan detail item lengkap, tidak ditemukan ketidaksesuaian subtotal maupun ID menu yang tidak terdaftar. Validasi total transaksi juga dilakukan dengan membandingkan total dengan penjumlahan subtotal per transaksi. Pada data dengan detail lengkap, tidak ditemukan ketidaksesuaian (0 transaksi). Total hanya tidak dapat divalidasi pada 3 transaksi (TRN06433, TRN06924, TRN07470) karena detail itemnya kosong. Selain itu, seluruh transaksi berstatus completed, sehingga tidak ada transaksi batal yang perlu difilter.

#### **6.5 Pemeriksaan Nilai Quantity**

Pemeriksaan quantity dilakukan untuk mengidentifikasi transaksi dengan jumlah pembelian yang relatif besar. Ditemukan 3 baris dengan quantity ≥ 15, yaitu 22 porsi pada TRN06099 dan 15 porsi pada dua item di TRN09369. Nilai tersebut tidak dihapus karena masih memungkinkan merupakan pembelian dalam jumlah besar yang valid. Baris tersebut diberi penanda is_bulk agar dapat dipisahkan atau dibandingkan pada tahap analisis.

#### **6.6 Hasil Data Preparation**

Setelah seluruh tahapan pemeriksaan dan pembersihan dilakukan, diperoleh lima dataset hasil preparation:

- menu_prepared.csv, berisi 52 baris data menu.

- transaksi_prepared.csv, berisi 4.517 baris item transaksi dengan detail lengkap.

- transaksi_perlu_review.csv, berisi 3 baris transaksi yang detail itemnya kosong.

- transaksi_level.csv, berisi 3.460 baris (satu baris per transaksi), termasuk 3 transaksi tanpa detail item.

- tiktok_prepared.csv, berisi 365 baris catatan harian performa akun TikTok dengan 15 kolom.

Pada data transaksi ditambahkan kolom datetime, hari (nama hari dalam bahasa Inggris), dan jam_ke sebagai turunan dari tanggal dan jam, serta kolom is_bulk dan jenis_item. Menu Ongkir terdaftar pada tabel menu, tetapi tidak muncul pada transaksi periode ini, sehingga seluruh baris berjenis produk. Kolom tambahan pada data TikTok dijelaskan pada 6.7.

#### **6.7 Data Preparation TikTok Overview** 

Dataset TikTok Overview diperiksa terlebih dahulu sebelum diolah. Tidak ditemukan nilai kosong, baris duplikat, maupun tanggal duplikat pada 365 baris data.

Kolom Date berisi teks tanggal dan nama bulan bahasa Indonesia tanpa informasi tahun (contoh: 23 November). Tahun pencatatan dipastikan dari akun TikTok Jotoast, yaitu 23 November 2025 sampai 22 November 2026. Berdasarkan informasi tersebut, kolom Date dikonversi menjadi kolom tanggal bertipe datetime. Hasil pemeriksaan menunjukkan data berurutan harian tanpa celah selama 365 hari.

Ditemukan lima nilai negatif pada kolom Comments, yaitu pada 30 Januari, 14 Maret, 26 April, 20 Mei, dan 28 Mei 2026. Nilai terkecil adalah -9 pada 20 Mei. Penyebab nilai negatif belum dapat dipastikan dari data yang tersedia, sehingga baris tersebut tidak dihapus dan nilai aslinya tidak diubah. Baris diberi penanda comments_negatif, dan dibuat kolom comments_bersih yang menghitung nilai negatif sebagai 0. Kolom ini hanya dipakai untuk menghitung total interaksi. Kolom Video Views, Profile Views, Likes, dan Shares tidak memiliki nilai negatif.

Selanjutnya ditambahkan beberapa kolom turunan untuk analisis BQ4:

- bulan dan hari (nama hari dalam bahasa Inggris), diturunkan dari kolom tanggal.

- total_interaksi, yaitu jumlah Likes, comments_bersih, dan Shares.

- rasio_interaksi, yaitu total interaksi dibagi Video Views.

- rasio_profil, yaitu Profile Views dibagi Video Views. Nilai minimum Video Views adalah 2, sehingga tidak ada pembagian dengan nol.

- is_lonjakan, penanda hari dengan Video Views di atas batas atas IQR (Q3 + 1,5 × IQR, yaitu 640,5 tayangan). Terdapat 38 hari yang ditandai. Data lonjakan tidak dihapus karena menjadi bahan utama analisis BQ4.

Hasil akhirnya disimpan sebagai tiktok_prepared.csv.

### **7. Exploratory Data Analysis (EDA)**

Exploratory Data Analysis (EDA) merupakan tahap analisis eksploratif yang dilakukan untuk memahami pola dan informasi yang terdapat dalam dataset. Pada tahap ini, dilakukan pengolahan dan visualisasi data untuk menjawab Business Questions yang telah ditentukan sebelumnya.

Analisis dilakukan menggunakan Python dengan library Pandas, Matplotlib, dan Seaborn. EDA pada proyek Jotoast difokuskan pada tiga analisis utama, yaitu analisis menu potensial untuk konten promosi (BQ1), pola penjualan berdasarkan hari dan jam (BQ2), serta kombinasi menu yang sering dibeli secara bersamaan (BQ3).

Selain ketiga analisis utama tersebut, dilakukan satu analisis tambahan mengenai performa akun TikTok Jotoast (BQ4). Analisis tambahan ini digunakan untuk memberikan gambaran mengenai tren tayangan dan interaksi akun berdasarkan data yang tersedia, sebagai informasi pendukung dalam evaluasi aktivitas promosi.

#### **7.1 BQ1: Analisis Menu Potensial untuk Konten Promosi**

Analisis pertama bertujuan untuk mengidentifikasi menu Jotoast yang paling potensial untuk dijadikan fokus konten promosi. Analisis menggunakan data transaksi per item yang digabungkan dengan informasi menu berdasarkan ID menu.

Beberapa indikator yang digunakan dalam analisis ini meliputi:

1.  **Jumlah penjualan:** menghitung total kuantitas setiap menu yang terjual selama periode pengamatan.

2.  **Omzet:** menghitung total nilai penjualan setiap menu berdasarkan penjumlahan subtotal transaksi.

3.  **Estimasi laba kotor:** menghitung estimasi laba kotor berdasarkan selisih harga jual dan HPP yang dikalikan dengan jumlah item terjual.

4.  **Perbandingan data bulk:** membandingkan hasil penjualan seluruh baris item dengan data reguler setelah baris item yang ditandai sebagai *bulk* dikeluarkan.

Hasil analisis menunjukkan bahwa **Chicken Pop (LH)** merupakan menu dengan performa paling menonjol. Menu ini menempati peringkat pertama dalam jumlah penjualan sebanyak 1.027 item, omzet sebesar Rp10.270.000, dan estimasi laba kotor sebesar Rp3.594.500.

Selain itu, Chicken Pop Korek dan Beef And Chesee juga menunjukkan performa yang baik karena konsisten berada di tiga besar pada ketiga indikator. Kategori Rice Bowl mendominasi daftar 10 menu dengan omzet dan estimasi laba kotor tertinggi.

Perbandingan dengan dan tanpa baris item *bulk* menunjukkan bahwa peringkat menu teratas tidak mengalami perubahan. Chicken Pop (LH) tetap menjadi menu dengan performa tertinggi meskipun jumlah penjualan, omzet, dan estimasi laba kotornya mengalami sedikit penurunan.

Visualisasi pada BQ1 menggunakan diagram batang horizontal (*horizontal bar chart*) untuk menampilkan 10 menu teratas berdasarkan jumlah penjualan, omzet, dan estimasi laba kotor. Visualisasi ini membantu membandingkan performa setiap menu berdasarkan ketiga indikator tersebut.

Berdasarkan hasil analisis, Chicken Pop (LH) direkomendasikan sebagai prioritas utama konten promosi, sedangkan Chicken Pop Korek dan Beef And Chesee dapat dijadikan menu pendukung. Mix (LH) juga dapat dipertimbangkan sebagai alternatif konten karena memiliki estimasi laba kotor yang relatif tinggi dibandingkan posisi jumlah penjualannya.

#### **7.2 BQ2: Pola Penjualan per Hari dan Jam**

Analisis kedua bertujuan untuk mengidentifikasi pola aktivitas penjualan Jotoast berdasarkan hari dan jam selama periode 1 September–31 Oktober 2026. Analisis menggunakan dataset transaksi_level.csv, dengan satu baris data merepresentasikan satu transaksi.

Analisis dilakukan melalui beberapa tahapan, yaitu:

1.  Menghitung rata-rata jumlah transaksi dan omzet berdasarkan nama hari.

2.  Membandingkan rata-rata transaksi dan omzet antarhari menggunakan visualisasi.

3.  Memeriksa tanggal dengan jumlah transaksi terendah untuk mengetahui pengaruh hari-hari dengan aktivitas penjualan rendah.

4.  Melakukan pemeriksaan sensitivitas dengan mengeluarkan tanggal 1–4 September 2026.

5.  Menganalisis jumlah transaksi dan omzet berdasarkan jam.

6.  Membandingkan pola transaksi berdasarkan jam antara hari Sabtu dan hari lainnya.

7.  Menghitung rata-rata transaksi berdasarkan kombinasi hari dan jam agar perbandingan mempertimbangkan jumlah hari pengamatan yang berbeda.

Hasil analisis menunjukkan bahwa dari 61 hari kalender selama periode pengamatan, terdapat 56 tanggal yang memiliki catatan transaksi. Berdasarkan tanggal yang memiliki data tersebut, hari Sabtu memiliki rata-rata jumlah transaksi dan omzet harian terendah, yaitu 48 transaksi dan Rp740.500 per hari. Perhitungan tersebut didasarkan pada enam hari Sabtu yang memiliki data transaksi.

Pemeriksaan sensitivitas dengan mengeluarkan tanggal 1–4 September menunjukkan bahwa Sabtu tetap menjadi hari dengan rata-rata transaksi dan omzet terendah. Dengan demikian, hasil tersebut tidak hanya dipengaruhi oleh rendahnya transaksi pada awal periode pengamatan.

Berdasarkan analisis jam, jumlah transaksi tertinggi secara keseluruhan terjadi pada pukul 19.00, yaitu sebanyak 379 transaksi dengan omzet Rp5.620.000. Sementara itu, jumlah transaksi terendah terjadi pada pukul 09.00, yaitu sebanyak 30 transaksi dengan omzet Rp443.000. Hasil ini menunjukkan bahwa aktivitas transaksi secara keseluruhan paling tinggi terjadi pada sore hingga malam hari.

Pada hari Sabtu, rata-rata transaksi tertinggi terjadi pukul 19.00, yaitu 7,3 transaksi per hari. Rata-rata transaksi juga relatif tinggi pada pukul 17.00 dan 18.00, masing-masing sebesar 5,7 dan 5,2 transaksi per hari. Sementara itu, rata-rata transaksi terendah terjadi pada pukul 22.00, yaitu 0 transaksi per hari. Dengan demikian, aktivitas transaksi pada hari Sabtu cenderung meningkat pada sore hingga malam hari dan mencapai puncak sekitar pukul 19.00.

Visualisasi pada BQ2 menggunakan diagram batang untuk membandingkan rata-rata transaksi dan omzet antarhari, serta diagram batang dan *heatmap* untuk melihat pola transaksi berdasarkan jam, hari, dan kombinasi hari dengan jam.

Berdasarkan hasil analisis, hari Sabtu dapat menjadi salah satu prioritas promosi karena memiliki rata-rata aktivitas penjualan terendah. Rentang pukul 17.00–19.00 dapat dijadikan waktu awal untuk menguji publikasi konten promosi sebelum periode transaksi tertinggi. Namun, hasil ini masih terbatas pada periode pengamatan dan enam hari Sabtu yang memiliki data transaksi.

#### **7.3 BQ3: Analisis Kombinasi Menu yang Sering Dibeli Bersamaan**

Analisis ketiga bertujuan untuk mengidentifikasi kombinasi menu yang paling sering muncul secara bersamaan dalam satu transaksi dan berpotensi menjadi inspirasi konten paket promosi.

Analisis menggunakan data transaksi per item yang telah digabungkan dengan informasi menu pada BQ1. Sebelum membentuk kombinasi menu, baris item yang ditandai sebagai *bulk* dikeluarkan agar analisis lebih berfokus pada pola pembelian reguler. Selain itu, setiap menu hanya dihitung satu kali dalam satu transaksi.

Analisis dilakukan melalui beberapa tahapan, yaitu:

1.  Memeriksa kelengkapan data dan jumlah menu berbeda dalam setiap transaksi.

2.  Mengidentifikasi kombinasi dua menu (*menu pairs*) yang muncul secara bersamaan dan menghitung frekuensi kemunculannya.

3.  Mengukur hubungan antar-menu menggunakan metrik asosiasi *Support*, *Confidence*, dan *Lift*.

4.  Memvisualisasikan 10 kombinasi menu dengan frekuensi kemunculan tertinggi.

Berdasarkan hasil analisis, setelah baris item *bulk* dikeluarkan, terdapat 4.514 baris data dengan 3.456 transaksi unik. Dari jumlah tersebut, ditemukan 859 transaksi yang memiliki minimal dua menu berbeda dan menghasilkan 355 kombinasi dua menu yang berbeda. Jumlah 859 transaksi merupakan hasil setelah baris item bulk dikeluarkan dan setiap menu dalam satu transaksi dihitung satu kali, sehingga hanya transaksi dengan minimal dua menu berbeda yang digunakan dalam analisis kombinasi menu.

Kombinasi Chicken Pop (LH) dan Chicken Pop Korek memiliki frekuensi kemunculan tertinggi dalam satu transaksi, yaitu sebanyak 51 kali. Posisi berikutnya ditempati oleh kombinasi Beef And Chesee dan Coklat Choco Crunchy sebanyak 32 kali.

Selain frekuensi kemunculan bersama, analisis juga menggunakan metrik asosiasi untuk mengetahui hubungan antar-menu. Hasilnya menunjukkan bahwa seluruh 10 kombinasi menu teratas memiliki nilai *Lift* di bawah 1. Hal ini menunjukkan bahwa kombinasi tersebut belum menunjukkan asosiasi pembelian positif berdasarkan pola transaksi yang dianalisis.

Visualisasi pada BQ3 menggunakan diagram batang horizontal (*horizontal bar chart*) untuk membandingkan frekuensi kemunculan 10 kombinasi menu teratas. Visualisasi ini membantu melihat kombinasi menu yang paling sering muncul dalam transaksi yang sama.

Berdasarkan hasil tersebut, kombinasi Chicken Pop (LH) dan Chicken Pop Korek dapat dijadikan inspirasi awal untuk konten promosi paket menu karena memiliki frekuensi kemunculan bersama tertinggi. Kombinasi Beef And Chesee dan Coklat Choco Crunchy juga dapat dipertimbangkan sebagai variasi konten. Namun, frekuensi kemunculan bersama yang tinggi belum menunjukkan adanya asosiasi pembelian positif. Oleh karena itu, kombinasi tersebut tetap perlu diuji melalui promosi untuk mengetahui efektivitasnya dalam meningkatkan pembelian bersama.

#### **7.4 BQ4 (Analisis Tambahan): Performa Akun TikTok** 

Sebagai analisis tambahan di luar tiga Business Questions utama, dilakukan analisis terhadap performa akun TikTok Jotoast berdasarkan jumlah tayangan video, kunjungan profil, dan interaksi audiens selama periode pengamatan 23 November 2025–22 November 2026. Analisis menggunakan dataset tiktok_prepared.csv yang telah melalui tahap Data Preparation.

Dataset yang digunakan terdiri dari 365 baris data dan 15 kolom, dengan satu baris merepresentasikan performa akun dalam satu hari.

Analisis dilakukan melalui beberapa tahapan, yaitu:

1.  Menghitung statistik deskriptif untuk mengetahui rata-rata, median, nilai minimum, dan maksimum setiap metrik performa.

2.  Menganalisis tren harian berdasarkan jumlah Video Views, Profile Views, dan total interaksi.

3.  Membandingkan rata-rata performa berdasarkan bulan untuk mengidentifikasi periode dengan aktivitas akun tertinggi.

4.  Menganalisis rata-rata performa berdasarkan hari dalam seminggu.

5.  Mengidentifikasi hari yang mengalami lonjakan tayangan video menggunakan metode Interquartile Range (IQR).

6.  Menghitung dan menganalisis rasio interaksi serta rasio kunjungan profil terhadap jumlah tayangan video.

Hasil statistik deskriptif menunjukkan bahwa rata-rata Video Views harian mencapai 314,47 dengan median 145. Sementara itu, rata-rata Profile Views sebesar 11,69 dan rata-rata total interaksi sebesar 8,64. Nilai maksimum Video Views tercatat sebanyak 7.030, Profile Views sebanyak 346, dan total interaksi sebanyak 236 dalam satu hari.

Hasil tersebut menunjukkan adanya perbedaan antara rata-rata dan median pada beberapa metrik. Hal ini mengindikasikan bahwa terdapat hari-hari tertentu dengan aktivitas akun yang jauh lebih tinggi dibandingkan hari lainnya. Selain itu, ditemukan nilai minimum komentar sebesar -9 yang merupakan anomali dan telah diberi penanda pada tahap Data Preparation. Untuk perhitungan total interaksi digunakan kolom comments_bersih.

Berdasarkan analisis tren harian, tanggal 4 April 2026 menjadi hari dengan performa tertinggi berdasarkan ketiga metrik yang diamati, yaitu 7.030 Video Views, 346 Profile Views, dan 236 total interaksi. Namun, tingginya jumlah tayangan tidak selalu diikuti oleh peningkatan kunjungan profil dan interaksi. Hal ini terlihat pada 21 Februari 2026 yang memperoleh 5.350 tayangan, tetapi hanya menghasilkan 3 kunjungan profil dan 21 interaksi.

Berdasarkan perbandingan rata-rata performa bulanan, April 2026 menjadi bulan dengan rata-rata performa tertinggi. Pada bulan tersebut, rata-rata Video Views mencapai 982,97, Profile Views sebesar 47,13, dan total interaksi sebesar 37,20. Sementara itu, Agustus 2026 menempati posisi berikutnya berdasarkan rata-rata Video Views, yaitu sebesar 751,81. Sebaliknya, Maret 2026 memiliki rata-rata Video Views terendah sebesar 28,81.

Analisis berdasarkan hari dalam seminggu menunjukkan bahwa Sabtu memiliki rata-rata Video Views tertinggi sebesar 490,29 dan rata-rata Profile Views tertinggi sebesar 17,06. Sementara itu, Minggu memiliki rata-rata total interaksi tertinggi sebesar 11,92. Adapun Kamis memiliki rata-rata total interaksi terendah sebesar 5,77, sedangkan Jumat memiliki rata-rata Profile Views terendah sebesar 8,85.

Selanjutnya, identifikasi lonjakan menggunakan metode Interquartile Range (IQR) menunjukkan bahwa terdapat 38 hari atau 10,41% dari keseluruhan pengamatan yang mengalami lonjakan tayangan. Sementara itu, sebanyak 327 hari atau 89,59% tidak mengalami lonjakan. Batas atas IQR yang digunakan untuk mengidentifikasi lonjakan adalah 640,5 Video Views.

Hari yang mengalami lonjakan memiliki rata-rata Video Views sebesar 1.545,26, Profile Views sebesar 54,68, dan total interaksi sebesar 43,45. Nilai tersebut lebih tinggi dibandingkan hari tanpa lonjakan, yang memiliki rata-rata Video Views sebesar 171,44, Profile Views sebesar 6,69, dan total interaksi sebesar 4,59.

Selain itu, analisis rasio menunjukkan bahwa rata-rata rasio interaksi tercatat sebesar 2,53%, sedangkan rata-rata rasio kunjungan profil terhadap tayangan video sebesar 3,72%. Kedua metrik tersebut digunakan untuk melihat perbandingan aktivitas interaksi dan kunjungan profil terhadap jumlah tayangan video.

Visualisasi pada BQ4 menggunakan beberapa jenis grafik, yaitu grafik garis (*line chart*) untuk melihat tren performa harian, diagram batang (*bar chart*) untuk membandingkan rata-rata performa bulanan dan berdasarkan hari, serta visualisasi perbandingan performa untuk mengidentifikasi lonjakan tayangan. Visualisasi tersebut membantu memahami perubahan performa akun selama periode pengamatan.

Berdasarkan hasil analisis, April 2026 dapat dijadikan periode acuan untuk mengevaluasi performa konten TikTok Jotoast. Sabtu dan Minggu juga dapat dipertimbangkan dalam pengujian jadwal publikasi konten. Hari-hari dengan lonjakan tayangan dapat dijadikan bahan evaluasi lebih lanjut dengan membandingkan catatan aktivitas promosi yang tersedia, apabila terdapat dokumentasi pendukung. Namun, berdasarkan dataset yang digunakan, penyebab terjadinya lonjakan belum dapat diidentifikasi secara langsung. Evaluasi juga perlu memperhatikan rasio interaksi dan kunjungan profil agar strategi konten tidak hanya berfokus pada peningkatan jumlah tayangan.

#### **7.5 Ringkasan Hasil EDA**

Berdasarkan hasil analisis terhadap tiga Business Questions utama (BQ1–BQ3), diperoleh beberapa temuan utama terkait potensi menu, pola aktivitas penjualan, dan kombinasi menu yang sering dibeli bersamaan. Selain itu, dilakukan analisis tambahan (BQ4) untuk memberikan gambaran mengenai performa dan interaksi akun TikTok Jotoast.

| **Business Question**                                               | **Hasil Utama**                                                                                                                                                                                         |
|---------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| BQ1 (Analisis Utama ) – Menu Potensial untuk Konten Promosi         | Chicken Pop (LH) menempati peringkat pertama berdasarkan jumlah penjualan, omzet, dan estimasi laba kotor.                                                                                              |
| BQ2 (Analisis Utama ) – Pola Penjualan per Hari dan Jam             | Sabtu memiliki rata-rata transaksi dan omzet terendah, sedangkan pukul 19.00 menjadi waktu dengan aktivitas transaksi tertinggi.                                                                        |
| BQ3 (Analisis Utama ) – Kombinasi Menu yang Sering Dibeli Bersamaan | Kombinasi Chicken Pop (LH) dan Chicken Pop Korek memiliki frekuensi kemunculan bersama tertinggi, yaitu 51 transaksi. Namun, seluruh 10 kombinasi menu teratas memiliki nilai *Lift* di bawah 1.        |
| BQ4 (Analisis Tambahan) – Performa Akun TikTok                      | April 2026 memiliki rata-rata Video Views, Profile Views, dan total interaksi tertinggi. Selain itu, terdapat 38 hari yang mengalami lonjakan tayangan atau sebesar 10,41% dari keseluruhan pengamatan. |

Hasil EDA ini digunakan sebagai dasar untuk menyusun temuan dan rekomendasi terkait strategi promosi Jotoast. Hasil analisis juga dapat menjadi bahan pertimbangan dalam menentukan prioritas menu promosi, waktu publikasi konten, kombinasi menu yang dapat diuji sebagai paket promosi, serta evaluasi performa akun TikTok dengan tetap memperhatikan keterbatasan data dan perlunya pengujian terhadap strategi yang diterapkan.

### **8. Data Quality Check and Validation**

Data Quality Check dilakukan untuk memastikan bahwa dataset menu, transaksi, dan TikTok Overview Jotoast memiliki kualitas dan konsistensi yang baik sebelum digunakan pada tahap pengolahan selanjutnya. Pemeriksaan pada data menu dan transaksi meliputi kelengkapan data (missing value), duplikasi, kesesuaian ID menu, konsistensi perhitungan subtotal dan total transaksi, serta nilai quantity yang relatif besar. Pemeriksaan pada data TikTok meliputi kelengkapan, duplikasi, nilai negatif, dan kesinambungan tanggal.

Hasil pemeriksaan kualitas data dirangkum dalam tabel berikut.

| **Pemeriksaan**              | **Hasil**             | **Keterangan**                                    |
|------------------------------|-----------------------|---------------------------------------------------|
| Missing value menu           | 0                     | Tidak ditemukan                                   |
| Missing value transaksi      | 3 baris               | Dipisahkan untuk review                           |
| Duplikat menu                | 0                     | Tidak ditemukan                                   |
| Duplikat transaksi           | 0                     | Tidak ditemukan                                   |
| ID menu tidak terdaftar      | 0                     | Seluruh ID cocok                                  |
| Subtotal tidak sesuai        | 0 pada detail lengkap | Konsisten                                         |
| Total transaksi tidak sesuai | 0 pada detail lengkap | Konsisten                                         |
| Total tidak dapat divalidasi | 3 transaksi           | Detail item kosong (TRN06433, TRN06924, TRN07470) |
| Status transaksi             | Semua completed       | Tidak ada yang perlu difilter                     |
| Quantity besar               | 3 baris (qty ≥ 15)    | Tidak dihapus, diberi penanda is_bulk             |
| Missing value TikTok         | 0                     | Tidak ditemukan                                   |
| Duplikat baris TikTok        | 0                     | Tidak ditemukan                                   |
| Duplikat tanggal TikTok      | 0                     | Tidak ditemukan                                   |
| Tanggal TikTok berurutan     | 365 hari              | Tanpa celah, 23 Nov 2025–22 Nov 2026              |
| Nilai negatif Comments       | 5 baris               | Tidak dihapus, diberi penanda comments_negatif    |
| Nilai negatif metrik lain    | 0                     | Video Views, Profile Views, Likes, Shares         |
| Lonjakan Video Views         | 38 hari               | Tidak dihapus, diberi penanda is_lonjakan         |

Berdasarkan hasil pemeriksaan pada tabel di atas, tidak ditemukan baris duplikat dan seluruh ID menu pada transaksi dengan detail lengkap telah sesuai dengan dataset menu. Perhitungan subtotal juga menunjukkan hasil yang konsisten dengan perkalian quantity dan harga saat transaksi.

Namun, terdapat tiga transaksi dengan detail item yang tidak lengkap sehingga nilai totalnya belum dapat divalidasi. Selain itu, ditemukan quantity pembelian yang relatif besar, yaitu 15 dan 22 porsi (TRN09369 dan TRN06099). Data tersebut tetap dipertahankan karena masih berpotensi merupakan transaksi yang valid.

Pada data TikTok, tidak ditemukan nilai kosong maupun duplikasi, dan seluruh tanggal tercatat berurutan harian selama 365 hari. Temuan yang perlu diperhatikan adalah lima nilai negatif pada Comments yang penyebabnya belum dapat dipastikan, serta 38 hari dengan Video Views jauh di atas nilai tipikal. Keduanya dipertahankan dengan penanda agar dapat ditinjau kembali pada tahap analisis.

Secara keseluruhan, data transaksi yang lengkap dapat digunakan pada tahap Data Transformation, sedangkan tiga transaksi yang memiliki missing value dipisahkan ke dalam file transaksi_perlu_review.csv untuk pemeriksaan lebih lanjut. Data TikTok dapat digunakan langsung untuk analisis BQ4 dengan memperhatikan penanda comments_negatif dan is_lonjakan.

### **9. Findings and Recommendations**

Bagian ini menyajikan temuan utama dari hasil Exploratory Data Analysis (EDA), insight yang diperoleh dari tiga Business Questions utama (BQ1–BQ3), serta rekomendasi yang dapat dipertimbangkan oleh Jotoast dalam menyusun strategi konten promosi. Selain itu, disajikan hasil analisis tambahan (BQ4) mengenai performa akun TikTok sebagai informasi pendukung untuk evaluasi aktivitas promosi. Rekomendasi difokuskan pada pemilihan menu yang ditampilkan, waktu publikasi konten, serta kombinasi menu yang dapat diuji sebagai paket promosi.

#### **9.1 Key Findings**

Berdasarkan hasil analisis terhadap tiga Business Questions utama (BQ1–BQ3), diperoleh beberapa temuan utama yang berkaitan dengan performa penjualan, pola transaksi, dan kombinasi pembelian menu Jotoast. Selain itu, dilakukan analisis tambahan (BQ4) untuk melihat pola performa akun TikTok Jotoast selama periode pengamatan. Temuan tersebut dijabarkan sebagai berikut:

**Temuan Utama (BQ1–BQ3)**

1.  **Chicken Pop (LH) merupakan menu dengan performa penjualan tertinggi.** Menu ini menempati peringkat pertama berdasarkan jumlah penjualan sebanyak 1.027 item, omzet sebesar Rp10.270.000, dan estimasi laba kotor sebesar Rp3.594.500. Hasil tersebut menunjukkan bahwa Chicken Pop (LH) memiliki potensi untuk dijadikan menu utama dalam konten promosi Jotoast.

2.  **Aktivitas transaksi berbeda berdasarkan hari dan jam.** Sabtu memiliki rata-rata jumlah transaksi dan omzet harian terendah dibandingkan hari lainnya, yaitu 48 transaksi dan Rp740.500 per hari. Sementara itu, pukul 19.00 merupakan waktu dengan jumlah transaksi tertinggi secara keseluruhan, yaitu 379 transaksi dengan omzet Rp5.620.000.

3.  **Terdapat beberapa kombinasi menu yang sering muncul dalam transaksi yang sama.** Kombinasi Chicken Pop (LH) dan Chicken Pop Korek memiliki frekuensi kemunculan bersama tertinggi, yaitu sebanyak 51 transaksi. Namun, seluruh 10 kombinasi menu teratas memiliki nilai *Lift* di bawah 1 sehingga belum menunjukkan asosiasi pembelian positif.

**Temuan Tambahan (BQ4)**

4.  **Performa akun TikTok Jotoast mengalami fluktuasi selama periode pengamatan.** Dari 365 data pengamatan harian, rata-rata Video Views tercatat sebesar 314,47, Profile Views sebesar 11,69, dan total interaksi sebesar 8,64. April 2026 menjadi bulan dengan rata-rata performa tertinggi berdasarkan ketiga metrik tersebut, yaitu 982,97 Video Views, 47,13 Profile Views, dan 37,20 total interaksi per hari.

5.  **Performa akun menunjukkan perbedaan berdasarkan hari dan lonjakan tayangan.** Sabtu memiliki rata-rata Video Views dan Profile Views tertinggi, masing-masing sebesar 490,29 dan 17,06. Sementara itu, Minggu memiliki rata-rata total interaksi tertinggi sebesar 11,92. Identifikasi lonjakan menggunakan metode IQR menunjukkan bahwa terdapat 38 hari atau 10,41% dari keseluruhan pengamatan yang mengalami lonjakan tayangan.

6.  **Jumlah tayangan tidak selalu diikuti oleh tingginya interaksi dan kunjungan profil.** Rata-rata rasio interaksi tercatat sebesar 2,53%, sedangkan rata-rata rasio kunjungan profil terhadap tayangan video sebesar 3,72%. Hal ini menunjukkan bahwa evaluasi performa akun perlu memperhatikan metrik interaksi dan kunjungan profil selain jumlah tayangan.

#### **9.2 Insights**

Berdasarkan temuan utama dari BQ1–BQ3 serta hasil analisis tambahan BQ4, terdapat beberapa insight yang dapat digunakan sebagai pertimbangan dalam menyusun strategi promosi Jotoast:

**Insight Utama (BQ1–BQ3)**

1.  **Mengutamakan menu dengan performa penjualan tinggi.** Chicken Pop (LH) dapat dijadikan menu unggulan dalam konten promosi karena memiliki jumlah penjualan, omzet, dan estimasi laba kotor tertinggi. Menu lain seperti Chicken Pop Korek dan Beef And Chesee juga dapat ditampilkan sebagai variasi konten.

2.  **Menyesuaikan strategi promosi dengan pola aktivitas transaksi.** Tingginya aktivitas transaksi pada pukul 19.00 dapat menjadi pertimbangan untuk menguji publikasi konten promosi menjelang waktu tersebut. Selain itu, rata-rata transaksi dan omzet yang lebih rendah pada hari Sabtu dapat menjadi peluang untuk mencoba konten promosi khusus pada hari tersebut.

3.  **Menggunakan kombinasi menu sebagai ide pengujian konten bundle.** Kombinasi menu dengan frekuensi kemunculan bersama tertinggi dapat dijadikan inspirasi untuk membuat konten paket promosi. Namun, frekuensi tersebut belum membuktikan adanya hubungan pembelian positif sehingga efektivitas penawaran *bundle* perlu diuji terlebih dahulu.

**Insight Tambahan (BQ4)**

4.  **Menjadikan periode dengan performa akun tinggi sebagai bahan evaluasi.** April 2026 menjadi periode dengan rata-rata Video Views, Profile Views, dan total interaksi tertinggi. Periode tersebut dapat dijadikan bahan evaluasi untuk meninjau perkembangan performa akun TikTok Jotoast. Namun, data agregat harian belum dapat menunjukkan secara langsung aktivitas atau karakteristik video tertentu yang berkaitan dengan peningkatan tersebut.

5.  **Mempertimbangkan perbedaan performa akun berdasarkan hari.** Sabtu memiliki rata-rata Video Views dan Profile Views tertinggi, sedangkan Minggu memiliki rata-rata total interaksi tertinggi. Perbedaan tersebut dapat menjadi pertimbangan awal dalam menguji jadwal publikasi konten dengan tujuan promosi yang berbeda.

6.  **Memperhatikan interaksi dan kunjungan profil selain jumlah tayangan.** Rata-rata rasio interaksi sebesar 2,53% dan rasio kunjungan profil sebesar 3,72% menunjukkan pentingnya memperhatikan respons audiens terhadap konten. Oleh karena itu, evaluasi performa promosi TikTok sebaiknya tidak hanya berfokus pada jumlah tayangan, tetapi juga pada interaksi dan kunjungan profil.

#### **9.3 Recommendations for Jotoast**

Berdasarkan hasil analisis dan insight yang diperoleh, rekomendasi berikut disusun dengan memprioritaskan hasil dari tiga Business Questions utama (BQ1–BQ3). Hasil analisis tambahan BQ4 digunakan sebagai bahan pendukung dalam mempertimbangkan evaluasi dan pengembangan aktivitas promosi melalui akun TikTok Jotoast.

**1. Rekomendasi Jenis Konten**

- **Konten menu unggulan:** Membuat konten foto atau video singkat yang menampilkan Chicken Pop (LH) sebagai menu utama. Konten dapat menonjolkan tampilan makanan, porsi, dan keunggulan menu untuk menarik perhatian calon pelanggan.

- **Konten variasi menu:** Menampilkan Chicken Pop Korek dan Beef And Chesee sebagai alternatif pilihan menu agar promosi tidak hanya berfokus pada satu produk.

- **Konten paket promosi (*bundle*):** Mencoba penawaran paket yang menggabungkan dua menu, seperti Chicken Pop (LH) dan Chicken Pop Korek. Kombinasi lainnya juga dapat diuji sebagai variasi. Hasil promosi perlu dievaluasi untuk mengetahui apakah penawaran tersebut dapat meningkatkan pembelian bersama.

- **Konten promosi khusus hari Sabtu:** Membuat konten dengan penawaran khusus atau promo terbatas pada hari Sabtu untuk menguji peluang peningkatan transaksi pada hari tersebut.

- **Konten yang mendorong interaksi:** Mengembangkan konten yang mengajak audiens untuk memberikan komentar, menyukai, atau membagikan video. Misalnya, melalui pertanyaan seputar menu favorit atau ajakan memilih menu yang ingin ditampilkan pada konten berikutnya.

- **Konten yang mendorong kunjungan profil:** Membuat konten promosi yang dilengkapi informasi menu, harga, dan identitas usaha serta ajakan untuk mengunjungi profil TikTok Jotoast.

**2. Rekomendasi Waktu Publikasi Konten**

- **Menjelang pukul 19.00:** Menguji publikasi konten promosi pada rentang pukul 17.00–19.00 agar konten dapat dilihat calon pelanggan sebelum waktu dengan aktivitas transaksi tertinggi.

- **Hari Sabtu:** Mencoba publikasi konten promosi khusus pada hari Sabtu untuk melihat apakah strategi tersebut dapat membantu meningkatkan rata-rata transaksi dan omzet harian.

- **Hari Sabtu dan Minggu:** Mempertimbangkan kedua hari tersebut sebagai alternatif jadwal pengujian publikasi konten TikTok. Sabtu dapat diuji dengan tujuan meningkatkan tayangan dan kunjungan profil, sedangkan Minggu dapat diuji untuk mendorong interaksi audiens. Rekomendasi ini didasarkan pada perbedaan rata-rata metrik performa akun, bukan pada bukti bahwa publikasi pada hari tersebut pasti menghasilkan performa lebih tinggi.

- **Evaluasi periode dengan performa tinggi:** Meninjau kembali data performa akun pada April 2026 sebagai bahan evaluasi. Peninjauan dapat dilakukan dengan membandingkan catatan aktivitas promosi yang tersedia, tanpa langsung menyimpulkan bahwa periode tersebut dipengaruhi oleh karakteristik konten tertentu.

Rekomendasi waktu tersebut merupakan usulan awal berdasarkan pola transaksi dan performa akun yang ditemukan, bukan waktu promosi yang sudah terbukti paling efektif. Oleh karena itu, Jotoast dapat melakukan pengujian pada beberapa waktu publikasi dan membandingkan hasilnya melalui jumlah transaksi, omzet, serta metrik performa TikTok.

#### **9.4 Expected Evaluation**

Untuk mengetahui efektivitas rekomendasi yang diterapkan, Jotoast dapat melakukan evaluasi berdasarkan beberapa indikator berikut:

**1. Evaluasi Penjualan dan Transaksi (BQ1–BQ3)**

1.  **Jumlah penjualan menu:** Membandingkan jumlah produk yang terjual sebelum dan sesudah konten promosi dipublikasikan untuk mengetahui perubahan penjualan setiap menu.

2.  **Omzet penjualan:** Mengamati perubahan omzet setelah promosi dilakukan untuk mengetahui kontribusi kegiatan promosi terhadap pendapatan penjualan.

3.  **Jumlah transaksi:** Membandingkan jumlah transaksi berdasarkan hari dan periode waktu publikasi konten untuk mengevaluasi kesesuaian waktu promosi dengan aktivitas transaksi pelanggan.

4.  **Frekuensi pembelian bersama:** Mengamati apakah penawaran *bundle* dapat meningkatkan jumlah transaksi yang berisi menu-menu yang dipromosikan.

**2. Evaluasi Performa Akun TikTok (BQ4 – Analisis Tambahan)**

5.  **Video Views:** Memantau jumlah tayangan video untuk mengetahui jangkauan dan ketertarikan awal audiens terhadap konten promosi.

6.  **Profile Views:** Mengamati jumlah kunjungan profil untuk mengetahui sejauh mana aktivitas promosi mendorong audiens mencari informasi lebih lanjut mengenai Jotoast.

7.  **Total interaksi:** Memantau jumlah Likes, Comments, dan Shares untuk mengevaluasi respons audiens terhadap konten yang dipublikasikan.

8.  **Rasio interaksi dan rasio kunjungan profil:** Membandingkan kedua rasio tersebut dari waktu ke waktu untuk mengetahui perkembangan respons audiens terhadap jumlah tayangan video.

Evaluasi tersebut dapat membantu Jotoast memantau perubahan penjualan, respons audiens, serta perkembangan performa akun TikTok secara keseluruhan. Hasil evaluasi penjualan dan transaksi dari BQ1–BQ3 menjadi dasar utama dalam menyusun strategi promosi, sedangkan hasil BQ4 dapat digunakan sebagai informasi pendukung untuk memantau perkembangan performa akun TikTok. Untuk mengetahui efektivitas setiap jenis konten atau waktu publikasi secara lebih spesifik, diperlukan pencatatan tambahan mengenai konten yang dipublikasikan, waktu publikasi, serta metrik performa masing-masing konten. Dengan demikian, strategi promosi selanjutnya dapat disusun berdasarkan hasil evaluasi penjualan dan performa akun, bukan hanya berdasarkan asumsi.

### **10. Data Handoff and Usage Guide**

Setelah seluruh proses Data Preparation selesai dilakukan, dataset hasil pengolahan disimpan dalam folder 02_Data_Cleaning. Dataset tersebut selanjutnya diserahkan kepada tahap Data Transformation untuk digunakan sebagai input pada proses pengolahan data berikutnya.

Adapun file yang dihasilkan dari tahap Data Preparation terdiri atas beberapa dataset dengan fungsi dan kegunaan yang berbeda. Rincian file yang diserahkan dapat dilihat pada tabel berikut.

| **Nama File**              | **Jumlah Baris** | **Kegunaan**                                                                                                      |
|----------------------------|------------------|-------------------------------------------------------------------------------------------------------------------|
| menu_prepared.csv          | 52               | Dataset menu yang telah diperiksa                                                                                 |
| transaksi_prepared.csv     | 4.517            | Dataset transaksi dengan detail item lengkap                                                                      |
| transaksi_perlu_review.csv | 3                | Catatan transaksi dengan detail item yang belum lengkap                                                           |
| transaksi_level.csv        | 3.460            | Satu baris per transaksi (termasuk 3 transaksi tanpa detail item), dipakai untuk analisis pola hari dan jam (BQ2) |
| tiktok_prepared.csv        | 365              | Satu baris per hari, dipakai untuk analisis performa dan interaksi akun TikTok (BQ4)                              |

Berdasarkan tabel di atas, terdapat empat file utama yang digunakan sebagai input pada tahap Data Transformation. File menu_prepared.csv dan transaksi_prepared.csv (satu baris per item) digunakan untuk analisis menu dan pasangan menu (BQ1 dan BQ3), dengan omzet dihitung dari kolom subtotal. File transaksi_level.csv (satu baris per transaksi) digunakan untuk analisis pola hari dan jam (BQ2). File tiktok_prepared.csv (satu baris per hari) digunakan untuk analisis performa dan interaksi akun TikTok (BQ4). Kolom total pada transaksi_prepared.csv berulang pada setiap item dalam satu transaksi, sehingga tidak boleh dijumlahkan langsung.

Pada data transaksi ditambahkan kolom datetime, hari, dan jam_ke (turunan dari tanggal dan jam), is_bulk (penanda quantity ≥ 15, data tidak dihapus), serta jenis_item (penanda produk atau ongkir). Pada data TikTok ditambahkan kolom tanggal, bulan, hari, comments_negatif, comments_bersih, total_interaksi, rasio_interaksi, rasio_profil, dan is_lonjakan. Kolom Comments asli tetap dipertahankan, sedangkan perhitungan total interaksi memakai comments_bersih.

Sementara itu, file transaksi_perlu_review.csv disimpan secara terpisah sebagai dokumentasi transaksi yang masih memiliki detail item belum lengkap. File ini tetap dipertahankan sebagai bahan evaluasi dan referensi apabila diperlukan peninjauan atau perbaikan data di kemudian hari.

## **B. SIDE QUEST - Supporting Development**

### **11. Dashboard**

Dashboard Jotoast dikembangkan menggunakan Streamlit untuk memvisualisasikan hasil analisis Data Science. Dashboard ini membantu pemilik Jotoast memahami performa penjualan dan akun TikTok sebagai bahan pertimbangan dalam menentukan strategi bisnis dan promosi.

Dashboard terdiri dari lima tab utama, yaitu Overview, BQ1, BQ2, BQ3, dan BQ4.

#### **11.1 Overview – Ringkasan Penjualan**

Menampilkan gambaran umum performa penjualan Jotoast, meliputi:

- Total transaksi.
- Total omzet.
- Rata-rata nilai transaksi.
- Tren omzet harian.
- Tabel detail transaksi.

Pengguna dapat melakukan penyaringan data berdasarkan rentang tanggal, hari, dan metode pembayaran.

#### **11.2 BQ1 – Analisis Performa Menu**

Menampilkan performa setiap menu berdasarkan jumlah penjualan dan omzet. Informasi yang disajikan meliputi:

- Total item terjual.
- Omzet setiap menu.
- Estimasi HPP setiap menu.
- Estimasi laba kotor setiap menu.
- Jumlah transaksi yang melibatkan setiap menu.
- Peringkat menu berdasarkan jumlah penjualan, omzet, dan estimasi laba kotor.

Pengguna dapat melakukan penyaringan berdasarkan rentang tanggal dan jumlah menu yang ingin ditampilkan.

Estimasi laba kotor dihitung dari omzet dikurangi estimasi HPP berdasarkan data HPP pada dataset menu. Perhitungan ini belum memperhitungkan biaya operasional lainnya.

#### **11.3 BQ2 – Analisis Pola Transaksi**

Menampilkan pola aktivitas transaksi berdasarkan hari dan jam untuk mengetahui waktu dengan aktivitas penjualan tertinggi. Informasi yang disajikan meliputi:

- Total transaksi dan omzet.
- Visualisasi jumlah transaksi dan omzet berdasarkan hari.
- Identifikasi hari dengan jumlah transaksi tertinggi.
- Visualisasi jumlah transaksi dan omzet berdasarkan jam.
- Identifikasi jam dengan jumlah transaksi tertinggi.
- Perbandingan rata-rata jumlah transaksi dan omzet per hari antara hari Sabtu dan hari lainnya.
- Tabel detail transaksi.

Analisis menggunakan seluruh data transaksi yang tersedia tanpa filter rentang tanggal.

#### **11.4 BQ3 – Analisis Kombinasi Menu**

Menampilkan kombinasi dua menu yang paling sering muncul dalam transaksi yang sama. Informasi yang disajikan meliputi:

- Jumlah transaksi yang memiliki data menu.
- Jumlah kombinasi menu unik.
- Frekuensi kemunculan kombinasi menu tertinggi.
- Grafik peringkat kombinasi menu berdasarkan frekuensi kemunculan.
- Tabel kombinasi menu beserta jumlah kemunculannya.

Pengguna dapat menentukan jumlah kombinasi menu yang ingin ditampilkan. Analisis menggunakan seluruh data transaksi tanpa filter rentang tanggal.

Hasil analisis dapat digunakan sebagai referensi untuk mempertimbangkan peluang pembuatan paket menu atau strategi promosi. Kombinasi yang muncul menunjukkan pola pembelian aktual, bukan berarti menu tersebut sudah dijual sebagai paket.

#### **11.5 BQ4 – TikTok Overview**

Menampilkan gambaran performa akun TikTok Jotoast berdasarkan data agregat harian, bukan performa masing-masing video. Informasi yang disajikan meliputi:

- Total Video Views.
- Total Profile Views.
- Total Likes, Comments, dan Shares.
- Total interaksi yang dihitung dari Likes, Comments, dan Shares.
- Tren Video Views harian.
- Tren Profile Views harian.
- Tren Likes, Comments, dan Shares harian.
- Identifikasi hari dengan jumlah Video Views tertinggi.
- Daftar 10 hari dengan jumlah Video Views tertinggi.
- Identifikasi hari dengan lonjakan Video Views berdasarkan metode Interquartile Range (IQR).

Pengguna dapat memilih rentang tanggal untuk melihat performa akun pada periode tertentu. Perhitungan total interaksi menggunakan kolom `comments_bersih`, yaitu kolom hasil penanganan nilai negatif pada Comments saat Data Preparation. Untuk data TikTok yang diunggah, kolom komentar dibersihkan dan identifikasi lonjakan dihitung kembali oleh dashboard.

#### **11.6 Pembaruan Data**

Dashboard menyediakan fitur unggah file CSV melalui sidebar untuk memperbarui dataset yang digunakan dalam visualisasi, meliputi:

- Data transaksi.
- Data menu.
- Data TikTok Overview.

File transaksi mentah yang diunggah akan diproses terlebih dahulu untuk menghasilkan data transaksi per transaksi dan data detail transaksi. Data menu digunakan untuk melengkapi informasi menu, sedangkan data TikTok akan diproses untuk menyesuaikan format tanggal, membersihkan nilai Comments, dan mengidentifikasi lonjakan Video Views.

Apabila pengguna tidak mengunggah file baru, dashboard akan menggunakan dataset yang telah disediakan dalam folder `02_Data_Cleaning`.

File yang diunggah hanya digunakan selama sesi dashboard berlangsung dan tidak disimpan secara permanen. Apabila halaman dimuat ulang, pengguna perlu mengunggah kembali file jika ingin menggunakan dataset tersebut.

#### **11.7 Akses Dashboard**

Dashboard dapat diakses secara online melalui Streamlit Community Cloud pada tautan berikut:

[https://jotoast-dashboard.streamlit.app/](https://jotoast-dashboard.streamlit.app/)

### **12. Model Prediksi Interaksi TikTok**

**Tujuan.** Memprediksi apakah besok interaksi TikTok Jotoast tinggi atau rendah, dari performa hari ini dan 7 hari terakhir, untuk membantu pemilik memilih hari unggah. Notebook: `04_Modeling.ipynb`.

**Data.** `02_Data_Cleaning/tiktok_prepared.csv`: 365 hari (23 Nov 2025 sampai 22 Nov 2026), data primer dari pemilik Jotoast. Tingkat interaksi = `rasio_interaksi` (total interaksi dibagi Video Views).

**Pencegahan kebocoran data.** Fitur hanya memakai data sampai hari ini, sedangkan target adalah hari berikutnya. Data dibagi berdasarkan waktu (80% awal untuk latih, 20% akhir untuk uji). Ambang dan penskalaan dihitung dari data latih saja. Model dipilih lewat validasi silang berurutan (`TimeSeriesSplit`) pada data latih, dan data uji dipakai sekali.

**Feature engineering dan pengaruhnya (Percobaan 1, Logistic Regression, F1-macro).**

| Paket fitur | CV latih | Uji |
|---|---|---|
| A. Hanya hari | 0,489 | 0,338 |
| B. Hari + performa hari ini | 0,533 | 0,405 |
| C. B + tren 7 hari | 0,560 | 0,463 |

**Hasil (F1-macro pada data uji).**

| Percobaan | Definisi kelas tinggi | Model terpilih | Uji | Kelas terbanyak | Sama seperti hari ini |
|---|---|---|---|---|---|
| 1 | Rasio besok di atas median data latih | Logistic Regression | 0,463 | 0,463 | 0,535 |
| 2 | Rasio besok di atas median 28 hari terakhir | Logistic Regression | 0,398 | 0,365 | 0,483 |

**Perbandingan 2 model.**

| Percobaan | Model | F1-macro CV (latih) | F1-macro uji | Akurasi uji |
|---|---|---|---|---|
| 1 (paket C) | Logistic Regression | 0,560 | 0,463 | 0,861 |
| 1 (paket C) | Random Forest | 0,432 | 0,455 | 0,833 |
| 2 | Logistic Regression | 0,434 | 0,398 | 0,525 |
| 2 | Random Forest | 0,432 | 0,425 | 0,574 |

Model dipilih berdasarkan F1-macro CV pada data latih, bukan skor data uji.

**Temuan.** Pada percobaan 1, kelas tinggi mencapai 50% di data latih tetapi hanya 13,9% di data uji karena rasio interaksi turun seiring waktu (rata-rata bulanan sekitar 0,035 pada awal data menjadi sekitar 0,012 pada Oktober dan November 2026), sehingga model menebak "rendah" untuk semua hari uji. Percobaan 2 dibuat setelah melihat hasil itu, memakai target relatif terhadap median 28 hari agar tidak terpengaruh pergeseran, dan proporsi kelas menjadi seimbang (0,417 latih, 0,426 uji). Namun model tetap tidak lebih baik dari pembanding "sama seperti hari ini".

**Kesimpulan.** Model tidak lebih baik dari pembanding sederhana, sehingga **tidak diintegrasikan ke aplikasi** dan tidak dipakai sebagai dasar keputusan konten.

**Keterbatasan.** Data hanya satu akun selama satu tahun, dan data uji hanya 61 sampai 72 hari. Jumlah views per bulan sangat berfluktuasi (rata-rata harian sekitar 29 sampai 983), dan interaksi dipengaruhi hal di luar data ini seperti isi video, algoritma, dan hari libur. Percobaan 2 didefinisikan ulang setelah hasil percobaan 1 terlihat, jadi skornya tidak boleh dibaca sebagai hasil yang diuji secara terpisah.

**File.** `models/tiktok_metrics.json` (percobaan 1), `models/tiktok_metrics_percobaan2.json` (percobaan 2). Berkas `.joblib` disimpan untuk reproduksi, bukan untuk dipakai di aplikasi.

## **C. PROJECT SUPPORT**

### **13. Tools and Technologies**

Berikut ini mencantumkan alat dan teknologi yang digunakan pada proses Data Science proyek Jotoast, mulai dari pemeriksaan data hingga dokumentasi.

<table>
<colgroup>
<col style="width: 30%" />
<col style="width: 30%" />
<col style="width: 39%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Kategori</strong></th>
<th><strong>Alat</strong></th>
<th><strong>Kegunaan</strong></th>
</tr>
<tr class="odd">
<th>Bahasa pemrograman</th>
<th>Python</th>
<th>Pemeriksaan, pembersihan, dan analisis data</th>
</tr>
<tr class="header">
<th>Pengolahan data</th>
<th>Pandas, NumPy</th>
<th>Membaca data CSV, membersihkan data, agregasi, dan membuat kolom turunan</th>
</tr>
<tr class="odd">
<th>Analisis pasangan menu</th>
<th>itertools, collections</th>
<th>Menghitung frekuensi kombinasi dua menu pada BQ3</th>
</tr>
<tr class="header">
<th>Visualisasi</th>
<th>Matplotlib, Seaborn</th>
<th>Diagram batang dan heatmap pada tahap EDA</th>
</tr>
<tr class="odd">
<th>Lingkungan kerja</th>
<th>Google Colab</th>
<th>Menjalankan notebook Data Understanding, Data Preparation, dan EDA</th>
</tr>
<tr class="header">
<th>Penyimpanan</th>
<th>Google Drive</th>
<th>Menyimpan data mentah, hasil pembersihan, dan notebook</th>
</tr>
<tr class="odd">
<th>Format data</th>
<th>CSV</th>
<th>Format dataset mentah dan hasil Data Preparation</th>
</tr>
<tr class="header">
<th>Dokumentasi</th>
<th>Microsoft Excel, Google Docs</th>
<th><p>Menyusun kamus data (Data_Dictionary_Jotoast.xlsx)</p>
<p>Menyusun README untuk laporan Data Science</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

### **14. Limitations and Future Work**

Bagian ini menjelaskan keterbatasan analisis Data Science proyek Jotoast serta rencana pengembangan yang dapat dilakukan selanjutnya. Keterbatasan tersebut berkaitan dengan cakupan, kelengkapan, dan bentuk data yang tersedia. Oleh karena itu, hasil analisis perlu dibaca sesuai dengan periode dan data yang digunakan.

#### **14.1 Limitations**

Data transaksi yang digunakan hanya mencakup periode 1 September–31 Oktober 2026, sehingga pola musiman belum dapat disimpulkan. Catatan transaksi juga hanya tersedia pada 56 dari 61 hari kalender. Dari sembilan hari Sabtu pada periode tersebut, hanya enam yang memiliki catatan transaksi, dan belum dapat dipastikan apakah sisanya disebabkan usaha tutup atau transaksi tidak tercatat.

Analisis menu memiliki keterbatasan karena tiga transaksi tidak mempunyai detail item sehingga tidak disertakan dalam perhitungan. Estimasi laba kotor hanya dihitung dari harga jual dan HPP, belum memperhitungkan biaya operasional. Selain itu, sepuluh pasangan menu teratas memiliki nilai *Lift* di bawah 1, sehingga belum menunjukkan asosiasi pembelian positif.

Data TikTok yang tersedia berupa agregat harian akun, sehingga performa tiap video, jenis konten, dan waktu publikasi tidak dapat dianalisis. Penyebab lima nilai negatif pada kolom Comments juga belum diketahui. Data *Insights* Instagram tidak tersedia, sementara periode data TikTok dan transaksi berbeda. Analisis ini juga tidak menguji hubungan sebab-akibat antara aktivitas TikTok dan penjualan.

Model prediksi interaksi TikTok juga memiliki keterbatasan karena hanya memakai data satu akun selama satu tahun, dengan data uji sebanyak 61 sampai 72 hari. Model belum lebih baik dari pembanding sederhana, sehingga tidak diintegrasikan ke aplikasi dan tidak dipakai sebagai dasar keputusan konten. Selain itu, percobaan 2 didefinisikan ulang setelah hasil percobaan 1 terlihat, sehingga skornya tidak dapat dibaca sebagai hasil yang diuji secara terpisah.

#### **14.2 Future Work**

Pengembangan selanjutnya dapat dimulai dengan mengumpulkan data transaksi dalam periode yang lebih panjang. Hari ketika usaha tutup juga perlu dicatat agar dapat dibedakan dari transaksi yang tidak terekam. Data yang lebih lengkap akan membantu memeriksa apakah pola penjualan yang ditemukan tetap konsisten.

Jotoast juga disarankan mencatat jenis konten, menu yang ditampilkan, waktu unggah, dan metrik setiap publikasi. Catatan tersebut dapat digunakan untuk menguji rekomendasi menu, paket promosi, dan jadwal publikasi. Hasil sebelum dan sesudah pengujian kemudian dibandingkan sebagai bahan evaluasi.

Model prediksi dapat dievaluasi ulang setelah data akun lebih panjang dan fitur tambahan seperti jenis konten, waktu unggah, dan hari libur tersedia. Model baru dapat diintegrasikan ke aplikasi apabila hasilnya lebih baik dari pembanding sederhana pada data uji.

### **15. Sources and References**

Referensi yang digunakan dalam dokumen ini mencakup rujukan metode analisis dan *library* yang dipakai pada proyek. Rujukan metode meliputi analisis asosiasi dan analisis data eksploratif, sedangkan *library* meliputi pengolahan data, visualisasi, dan pemodelan. Seluruh referensi tersebut mendukung pelaksanaan analisis pada tahap *Exploratory Data Analysis* dan pemodelan.

#### **15.1 Sources**

Sumber data utama proyek ini berasal dari pemilik dan akun media sosial Jotoast. Informasi permasalahan usaha diperoleh melalui wawancara dengan pemilik pada 22 Oktober 2026. Data menu dan transaksi mencakup periode 1 September–31 Oktober 2026, sedangkan data TikTok Overview mencakup periode 23 November 2025–22 November 2026.

#### **15.2 References**

Agrawal, R., Imieliński, T., & Swami, A. (1993). Mining association rules between sets of items in large databases. *Proc. ACM SIGMOD*, 207–216. https://doi.org/10.1145/170035.170072

Harris, C. R. (2020). Array programming with NumPy. *Nature*, *585*(7825), 357-362. https://doi.org/10.1038/s41586-020-2649-2

Hunter, J. D. (2007). Matplotlib: A 2D graphics environment. *Computing in Science & Engineering*, *9*(3), 90-95. https://doi.org/10.1109/MCSE.2007.55

McKinney, W. (2010). Data structures for statistical computing in Python. *Proc. 9th Python in Science Conference*, 56-61. https://doi.org/10.25080/Majora-92bf1922-00a

Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V., Thirion, B., Grisel, O., Blondel, M., Prettenhofer, P., Weiss, R., Dubourg, V., Vanderplas, J., Passos, A., Cournapeau, D., Brucher, M., Perrot, M., & Duchesnay, É. (2011). Scikit-learn: Machine learning in Python. *Journal of Machine Learning Research*, *12*, 2825–2830.

Tukey, J. W. (1977). *Exploratory Data Analysis*. Addison-Wesley.

Waskom, M. L. (2021). seaborn: statistical data visualization. *Journal of Open Source Software*, *6*(60), 3021. https://doi.org/10.21105/joss.03021

### **16. Team Contribution**

Pengerjaan proyek Jotoast melibatkan tiga bidang, yaitu Data Science, Gen AI, dan Full-stack. Bagian Data Science dikerjakan oleh dua anggota berikut.

| **Anggota**                 | **Peran**    |
|-----------------------------|--------------|
| Dewi Rahma Fauziah          | Data Science |
| Kharisma Rosary Fitri Sanda | Data Science |

Kontribusi Tim Data Science meliputi:

- *Data Understanding* dan *Data Preparation* pada data menu, transaksi, dan TikTok.

- *Exploratory Data Analysis* untuk menjawab BQ1–BQ4.

- Penyusunan kamus data dan dokumentasi proyek.

- Penyusunan temuan dan rekomendasi promosi.

- Pengembangan *dashboard* Streamlit dan model
