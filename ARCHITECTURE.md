# Desain Arsitektur Sistem Scalable

## 1. Topologi Arsitektur
Sistem ini menggunakan arsitektur **Microservices Sederhana** dengan pola **Load Balancer Architecture**.

**Komponen Utama:**
1.  **Client**: Pengguna yang mengakses sistem via HTTP (Browser/Script).
2.  **Load Balancer (Nginx)**: 
    -   Bertindak sebagai *Reverse Proxy* dan pintu gerbang utama.
    -   Menerima request pada Port 80.
    -   Mendistribusikan trafik ke instance aplikasi yang tersedia.
    -   Menyembunyikan detail topologi backend dari dunia luar (Security).
3.  **Application Cluster (Node.js Express)**:
    -   Sekumpulan kontainer aplikasi yang identik (replicas).
    -   *Stateless*: Tidak menyimpan sesi user di memori lokal, sehingga request bisa ditangani oleh instance mana saja.
    -   Merespon request dengan ID unik (Hostname) untuk membuktikan scaling.

## 2. Prinsip Desain
### A. Scalable (Dapat Diskalakan)
-   **Horizontal Scaling**: Sistem didesain untuk menambah kapasitas dengan menambah jumlah *instance* (container), bukan memperbesar spesifikasi server (Vertical Scaling).
-   Diimplementasikan menggunakan Docker Compose `--scale`.

### B. Reliable (Andal)
-   **Redundansi**: Aplikasi berjalan lebih dari satu instance. Jika satu instance mati, instance lain tetap melayani User.
-   **Auto-Restart**: Menggunakan kebijakan `restart: always` pada Docker. Jika aplikasi crash, Docker akan menghidupkannya kembali otomatis.
-   **Failover**: Nginx dikonfigurasi dengan `proxy_next_upstream` untuk mengalihkan trafik jika backend terpilih error atau timeout.

### C. Secure (Aman)
-   **Reverse Proxy**: Client tidak pernah mengakses backend (port 3000) secara langsung. Hanya port 80 (Nginx) yang terekspos.
-   **Header Security**: Nginx menyembunyikan versi server dan menambahkan header keamanan HTTP dasar.
-   **Internal Network**: Komunikasi antar service terjadi di jaringan privat Docker yang terisolasi.

## 3. Diagram Alur Data
[ Client ] ---> (Port 80) [ Nginx Load Balancer ] 
                                  |
                                  +---> [ App Instance 1 ]
                                  |
                                  +---> [ App Instance 2 ]
                                  |
                                  +---> [ App Instance 3 ]
