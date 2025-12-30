# TUGAS 15 KOMPUTASI AWAN DAN TERDISTRIBUSI

**KELOMPOK TERSESAT**
*   Muhamad Dzaky Fazli (103012300094)
*   Athila Ramdani Saputra (103012300132)
*   Dandy Fadilla (103012300180)
*   Tegar Narendra Putra (103012300254)

---

## Deskripsi Proyek
Aplikasi situs web sederhana (Node.js) yang dirancang untuk mendemonstrasikan **Horizontal Scaling** menggunakan Docker dan Nginx sebagai Load Balancer.

## Persyaratan
1.  [Docker Desktop](https://www.docker.com/products/docker-desktop/) (Harus sudah terinstall dan berjalan)
2.  Python (untuk menjalankan script testing, opsional)

## Cara Menjalankan (Implementasi)

### 1. Build dan Jalankan Sistem
Buka terminal di folder ini, lalu jalankan perintah berikut untuk membuat 3 replika aplikasi:

```bash
docker-compose up --build --scale app=3
```

Tunggu hingga semua service berjalan. Anda akan melihat log dari nginx dan 3 instance app.

### 2. Akses Manual
Buka browser dan akses: `http://localhost`
- Refresh halaman berkali-kali.
- Perhatikan field `"instanceId"` pada JSON yang muncul. ID tersebut akan berubah-ubah (misal: `1a2b3c...`, `5e6f...`) yang menandakan request dilayani oleh server yang berbeda.

### 3. Pengujian Scaling (Load Test)
Untuk membuktikan bahwa beban terdistribusi, jalankan script python yang telah disediakan di terminal baru (terminal docker jangan ditutup):

```bash
pip install requests
python test_scaling.py
```

**Hasil yang diharapkan:**
Anda akan melihat output statistik seperti ini, yang menunjukkan request dibagi rata ke 3 server:

```
Response Distribution (Instance ID : Count):
82f4e9a1b2c3: 34
19d3e8a2b5d1: 33
8c7d6e5f4a3b: 33
```

## Struktur File
*   `app/`: Source code aplikasi Node.js
*   `nginx/`: Konfigurasi Load Balancer
*   `docker-compose.yml`: Orkestrasi Container
*   `ARCHITECTURE.md`: Penjelasan detail desain arsitektur (Scalable, Reliable, Secure)
