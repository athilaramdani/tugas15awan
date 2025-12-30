# Laporan Tugas 15 Komputasi Awan dan Terdistribusi
**Kelompok Tersesat**

---

## 1. Buatlah website/aplikasi sederhana yang dapat melakukan scaling pada saat terdapat banyak permintaan dari user

### a. Desainlah arsitektur yang akan Anda gunakan! Sistem harus scalable, reliable dan aman.

Kami merancang sistem **Load Balancing Architecture** berbasis Microservices menggunakan Docker. Desain ini memastikan sistem mampu menangani lonjakan trafik dengan membagi beban kerja ke beberapa server replika.

**Diagram Topologi:**
*(Masukkan screenshot/diagram arsitektur jika ada, atau gunakan diagram teks berikut)*

```mermaid
graph LR
    User[Clients] -->|HTTP:80| Nginx[Load Balancer]
    subgraph "Docker Internal Network (Isolated)"
        Nginx -->|Round Robin| App1[App Instance 1]
        Nginx -->|Round Robin| App2[App Instance 2]
        Nginx -->|Round Robin| App3[App Instance 3]
    end
```

**Prinsip Desain:**
1.  **Scalable (Horizontal Scaling)**:
    *   Sistem menggunakan **Load Balancer (Nginx)** sebagai pintu gerbang utama. Load balancer mendistribusikan trafik masuk ke beberapa *instance* aplikasi (replika) secara bergantian (*Round Robin*).
    *   Jika trafik meningkat, kita cukup menambah jumlah container aplikasi (`--scale app=N`) tanpa perlu mematikan sistem atau melakukan upgrade hardware (*vertical scaling*).

2.  **Reliable (Andal & High Availability)**:
    *   **Redundansi**: Aplikasi dijalankan dalam beberapa salinan (replika). Jika satu server *down*, Nginx dikonfigurasi (`proxy_next_upstream`) untuk otomatis mengalihkan permintaan ke server lain yang sehat.
    *   **Auto-Recovery**: Docker Compose dikonfigurasi dengan `restart: always`, memastikan service yang *crash* akan dihidupkan kembali secara otomatis.

3.  **Secure (Aman)**:
    *   **Isolasi Jaringan**: Server aplikasi (Backend) berjalan di jaringan privat Docker dan port aslinya (3000) **tidak diekspos** ke publik.
    *   **Reverse Proxy**: Pengguna hanya berinteraksi dengan Nginx di Port 80. Nginx bertindak sebagai *shield* yang menyembunyikan IP dan struktur internal server backend dari dunia luar. Header keamanan seperti `X-Frame-Options` juga diterapkan.

---

### b. Implementasikan desain Anda!

Implementasi dilakukan menggunakan **Docker Compose** yang menggabungkan service `nginx` (Load Balancer) dan `app` (Aplikasi Node.js).

**1. Aplikasi Backend (Node.js)**
Aplikasi ini adalah REST API sederhana yang juga melayani Dashboard UI Monitoring. Setiap instance aplikasi memiliki identitas unik (`instanceId`) yang diambil dari Hostname container untuk membuktikan bahwa request dilayani oleh server yang berbeda-beda.

**2. Load Balancer (Nginx Config)**
Konfigurasi Nginx sebagai *Reverse Proxy* dan *Load Balancer*:

```nginx
http {
    upstream backend_servers {
        server app:3000; # Mengarah ke semua replika 'app'
    }
    server {
        listen 80;
        location / {
            proxy_pass http://backend_servers; # Teruskan traffic ke upstream
        }
    }
}
```

**3. Orkestrasi (Docker Compose)**
Perintah untuk menjalankan sistem dengan 3 replika server aplikasi:

```bash
docker-compose up --build --scale app=3
```

**Tampilan Dashboard Monitoring:**
Sistem dilengkapi dengan Dashboard Visual untuk memantau server mana yang sedang aktif melayani request secara *real-time*.

![Tampilan Dashboard Monitoring (screenshotdsm1.png)](screenshotdsm1.png)
*(Gambar di atas menunjukkan dashboard sistem yang berjalan dengan 3 instance server yang aktif)*

---

### c. Uji hasil implementasi Anda!

Kami melakukan pengujian dengan dua metode: **Monitoring Visual** dan **Load Testing Script**.

**1. Pengujian Fungsional (Visual)**
Saat melakukan *refresh* atau menekan tombol request berulang kali di dashboard, terlihat bahwa server yang merespon ("Last Responder") berubah-ubah secara bergantian.

![Tampilan Dashboard Saat Load Tinggi (screenshotdsm2.png)](screenshotdsm2.png)
*(Terlihat pada log aktivitas dashboard bahwa request dilayani bergantian oleh ID server yang berbeda: `cdcf98...`, `5e372...`, `ec33e...`)*

**2. Pengujian Beban (Load Test)**
Kami menjalankan script Python untuk "menembak" server dengan **100 request simultan**.

**Perintah:**
```bash
python test_scaling.py
```

**Hasil Log (Bukti Terminal):**
Dari log terminal, terlihat Nginx mendistribusikan trafik secara merata ke ketiga container (`app-1`, `app-2`, `app-3`).

Log dari terminal (`run1.txt`) menunjukkan:
```
app-1 | Request handled by 5e372a4cb418
app-2 | Request handled by ec33ea130fdc
app-3 | Request handled by cdcf985d0277
...
```
Trafik terdistribusi merata, membuktikan bahwa Load Balancer bekerja dengan baik dan sistem berhasil melakukan *scaling*.

**Kesimpulan Pengujian:**
Sistem terbukti **Scalable** (mampu menangani banyak request dengan membagi beban), **Reliable** (tetap berjalan stabil meski dibebani trafik), dan **Aman** (backend terisolasi).