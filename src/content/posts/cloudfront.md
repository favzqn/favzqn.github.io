---
title: 'Serve Files Lebih Cepat dengan CloudFront CDN'
pubDate: '2022-10-17'
description: 'Cara menggunakan Amazon CloudFront sebagai CDN untuk mempercepat pengiriman file dari S3 ke pengguna di seluruh dunia menggunakan edge locations.'
tags: ['aws', 'cloudfront', 'cdn', 's3']
category: 'engineering'
lang: 'id'
---

![docs.aws.amazon.com](https://miro.medium.com/v2/resize:fit:1196/format:webp/0*szZE95ecnMgR17Rb.png)

Amazon CloudFront adalah sebuah layanan <mark>content delivery network (CDN)</mark>. Kita dapat mempercepat pengiriman file statis melalui protokol HTTP/HTTPS karena <mark>CloudFront secara otomatis memilih edge location terdekat</mark>. Layanan ini tersebar di seluruh dunia—2 di Australia, 2 di Amerika Selatan, 13 di Asia, 16 di Eropa, dan 20 di Amerika Serikat—serta dapat dipantau performanya melalui <mark>Amazon CloudWatch</mark>.

Di tulisan ini, kita akan:

*   Membuat CloudFront distribution
*   Mengarahkan request pengguna ke domain distribution (bukan domain S3) agar <mark>CDN memilih edge location terdekat</mark>

## Prerequisites:

*   Siapkan file statis pada Amazon S3 bucket yang sudah <mark>ACLs enabled dan publicly accessible</mark>.

- Pergi ke menu CloudFront, lalu klik **Create distribution**.

![Form Create distribution di console CloudFront](https://miro.medium.com/v2/resize:fit:994/format:webp/1*8NGUK9v4NvMWCJ13n8lS_w.png)![Pengisian form Create distribution](https://miro.medium.com/v2/resize:fit:1008/format:webp/1*FMmyCphn5OY9voWpZFR7bQ.png)

- Pada dropdown **Origin domain**, pilih S3 bucket yang sudah disiapkan, lalu klik **Create control setting**.

![Pemilihan origin domain S3 pada pengaturan distribution](https://miro.medium.com/v2/resize:fit:1400/format:webp/1*uPZcf-6juChe8VQITZqjfw.png)

- Masukkan nama bucket, pastikan opsi **Signing behavior** diset ke <mark>Sign requests</mark>, lalu klik **Create**.

![Pengaturan Signing behavior: Sign requests](https://miro.medium.com/v2/resize:fit:1400/format:webp/1*h-OUppbrTeB69tSxdMucuQ.png)

- Di bagian **Settings**, pilih price class. Contohnya, gunakan <mark>"Use all edge locations (best performance)"</mark> untuk jangkauan maksimum. Jika ingin hemat biaya, pilih price class yang lebih terbatas.

![Pilihan price class CloudFront](https://miro.medium.com/v2/resize:fit:1400/format:webp/1*Y8Hqvasmv81a6caM_CS9QQ.png)

- Biarkan pengaturan lainnya default, kemudian klik **Create distribution**.

![Tombol Create distribution pada formulir](https://miro.medium.com/v2/resize:fit:1400/format:webp/1*bgmETgbbxw9BvV3UspRk0Q.png)

- Setelah distribution aktif, bandingkan kecepatan akses file langsung dari S3 dengan domain CloudFront. <mark>Gunakan domain distribution</mark> saat pengguna mengunduh file, dan amati perbedaannya—biasanya CloudFront memuat lebih cepat dibanding akses langsung ke S3.

![Perbandingan waktu akses file via S3 langsung dan domain CloudFront](https://miro.medium.com/v2/resize:fit:2000/format:webp/1*dwtDAutJe2_ry93oBQBwdg.png)

![Hasil akses file menggunakan domain distribution CloudFront](https://miro.medium.com/v2/resize:fit:1400/format:webp/1*PgPxnqpcuzrC097xNatqDg.png)

## Kenapa CloudFront lebih cepat?

Tiga mekanisme utama yang membuat CloudFront unggul:

*   <mark>Edge location terdekat</mark> — permintaan user dilayani dari PoP terdekat, bukan dari region bucket (misalnya `ap-southeast-1`). Round-trip time turun drastis untuk user jauh.
*   <mark>Cache di edge</mark> — objek yang sudah pernah diminta disimpan di edge. Request berikutnya dilayani tanpa kembali ke origin (S3), sehingga latensi dan biaya *data transfer out* turun.
*   <mark>Koneksi warm ke origin</mark> — CloudFront mempertahankan koneksi ke S3, mengurangi overhead handshake untuk setiap pengambilan.

## Tips setelah distribution aktif

*   <mark>Invalidasi cache</mark> — setelah meng-upload versi baru file dengan nama yang sama, jalankan invalidasi (`/path/file`) atau, lebih baik, gunakan versi nama file (cache busting) agar user langsung mendapat konten terbaru.
*   <mark>Price class</mark> — "Use all edge locations" memberi performa terbaik; price class terbatas (misalnya hanya Amerika Utara + Eropa) lebih murah bila mayoritas user memang di region tersebut.
*   <mark>Pantau via CloudWatch</mark> — metrik seperti `Requests`, `BytesDownloaded`, dan `4xxErrorRate` membantu mendeteksi masalah sebelum user komplain.
*   <mark>HTTPS</mark> — untuk domain sendiri, siapkan sertifikat di AWS Certificate Manager (ACM) agar tetap bisa HTTPS tanpa biaya sertifikat tambahan.

## CloudFront atau akses S3 langsung?

| Skenario | Pilihan |
|---|---|
| User tersebar di banyak negara | CloudFront |
| File jarang berubah, trafik besar | CloudFront (cache) |
| Hanya butuh akses dari satu region, budget ketat | S3 langsung |
| Perlu blokir akses per negara / signed URL | CloudFront (geo-restriction + signed URL) |

Catatan: S3 bucket yang digunakan di tulisan ini <mark>publicly accessible</mark>. Untuk produksi, pertimbangkan OAI/OAC CloudFront agar file hanya bisa diakses lewat distribution.

## FAQ

**Apakah CloudFront menghapus biaya S3?**
Tidak sepenuhnya. Biaya storage S3 tetap ada; yang berkurang biasanya biaya *data transfer out* karena banyak request dilayani dari cache edge.

**Berapa lama propagation pembuatan distribution?**
Biasanya beberapa menit. Status berubah dari *Deploying* ke *Enabled*.

**Apakah file S3 harus public?**
Tidak wajib. Dengan Origin Access Control (OAC), bucket bisa privat dan hanya CloudFront yang boleh mengambil file.

**Bagaimana cara mengecek apakah file sudah dilayani dari cache?**
Buka DevTools → Network → klik file → lihat header `X-Cache: Hit from CloudFront`. `Miss` berarti edge meminta ulang ke origin.

**Apakah CloudFront bisa dipakai untuk video streaming?**
Bisa—CloudFront terintegrasi dengan AWS MediaStore/MediaPackage untuk HLS/DASH. Untuk kebutuhan sederhana, distribusi statis pun sudah cukup.
