---
title: 'Automate Code Review dengan Amazon CodeGuru'
pubDate: '2022-11-12'
description: 'Panduan menggunakan Amazon CodeGuru untuk otomatisasi code review berbasis machine learning dan integrasi dengan AWS CodeCommit.'
tags: ['aws', 'codeguru', 'code-review', 'devops']
category: 'engineering'
lang: 'id'
---

![https://aws.amazon.com/](https://miro.medium.com/v2/resize:fit:1400/format:webp/0*dYLMVPBTxZ84okmD.png)

Amazon CodeGuru adalah sebuah <mark>_code review automation service_ dari AWS</mark> yang bisa membantu mengevaluasi _code_ kita, dan <mark>merekomendasikan _code_ terkait _performance_ aplikasi</mark> kita. Amazon CodeGuru ini <mark>menggunakan machine-learning untuk mendeteksi _defect_</mark> pada code. Untuk saat ini, <mark>hanya bahasa pemrograman Java saja yang di-support</mark>. Di tulisan ini kita akan mencoba mengasosiasikan AWS CodeCommit dengan Amazon CodeGuru.

Prerequisites: <mark>Silahkan buat code repository terlebih dahulu di Amazon CodeCommit</mark>.

Setelah code repository terbuat, <mark>buka halaman Amazon CodeGuru</mark>, dan buka sub-menu Repositories. Lalu klik <mark>Associate repository and run analysis</mark>.

![Menu Repositories CodeGuru dengan tombol Associate repository and run analysis](https://miro.medium.com/v2/resize:fit:1400/format:webp/1*8kBylENPDr_dA11pKKHHtQ.png)

<mark>Pilih AWS CodeCommit sebagai source provider</mark>, dan pilih juga repository locationnya.

![Formulir associate repository dengan source provider CodeCommit](https://miro.medium.com/v2/resize:fit:1400/format:webp/1*YqBt4azEAx309cdR0UE7Jw.png)

Lalu <mark>pilih branch yang nantinya akan di-scan</mark> oleh Amazon CodeGuru, lalu Asosiasikan.

![Pemilihan branch repository untuk dianalisis CodeGuru](https://miro.medium.com/v2/resize:fit:1400/format:webp/1*eDRFolMfboHkYcmvWITZmw.png)

Sekarang, <mark>coba commit dan push code</mark> tersebut ke repo Amazon CodeCommit. Jika sudah, <mark>buat pull request</mark>.

![Daftar commit pada repository CodeCommit](https://miro.medium.com/v2/resize:fit:1400/format:webp/1*sszpfJMyuC6mFfYloqp3iw.png)

![Halaman pembuatan pull request di CodeCommit](https://miro.medium.com/v2/resize:fit:2000/format:webp/1*bvWjT2RXD8e5Z3gKnOr7uQ.png)

![Detail pull request dengan pemeriksaan CodeGuru](https://miro.medium.com/v2/resize:fit:1400/format:webp/1*GE8n9zk6cWUy1FPhLa7Z0g.png)

![Tab changes pada pull request](https://miro.medium.com/v2/resize:fit:2000/format:webp/1*36IgA0DYyGAmj5g6PVeyqw.png)

Di tab _Changes_, Amazon CodeGuru akan <mark>memberi komen jika ada code yang bisa di-_fix_ atau di-_improve_</mark>.

![Komentar temuan CodeGuru pada baris kode di pull request](https://miro.medium.com/v2/resize:fit:1400/format:webp/1*aCcWSfqpIhmCyHkJZznCiw.png)

## Apa yang dianalisis CodeGuru Reviewer?

CodeGuru Reviewer menandai potensi masalah pada kode, di antaranya:

*   <mark>Defect tersembunyi</mark> — null pointer, resource yang tidak ditutup, race condition, dan bug serupa yang lolos dari review manual.
*   <mark>Kebiasaan kode yang berisiko</mark> — penanganan exception yang tidak konsisten, kode duplikat, dan pola yang rawan bug.
*   <mark>Saran perbaikan</mark> — setiap temuan disertai penjelasan dan, untuk kasus tertentu, saran perbaikan yang bisa langsung diterapkan.

Temuan muncul sebagai komen otomatis di pull request, sehingga <mark>reviewer manusia fokus pada desain dan business logic</mark>, bukan mencari bug mekanis.

## Kapan sebaiknya dipakai?

*   Repo **Java** (bahasa yang didukung sejak awal) dengan aktivitas commit rutin.
*   Tim yang ingin *second pair of eyes* konsisten tanpa menambah beban review.
*   Proyek dengan standar kualitas tinggi di mana defect mahal biayanya.

## Batasan yang perlu diketahui

*   <mark>Cek dulu status layanan</mark> di halaman resmi Amazon CodeGuru sebelum mengadopsi—ketersediaan layanan AWS bisa berubah dari waktu ke waktu.
*   Analisis berbasis machine learning bisa menghasilkan *false positive*; tetap perlakukan temuan sebagai saran, bukan vonis.
*   Kualitas temuan meningkat seiring banyaknya code yang dianalisis—ekspektasikan hasil terbaik setelah beberapa pull request pertama.

## FAQ

**Apakah CodeGuru menggantikan code review manusia?**
Tidak. CodeGuru menangkap pola yang mudah terlewat; keputusan arsitektur dan domain tetap perlu review manusia.

**Berapa biayanya?**
AWS menagih per analisis/penggunaan layanan. Cek halaman pricing resmi AWS untuk angka terbaru.

**Apakah mendukung bahasa selain Java?**
Dukungan bahasa berkembang sejak tulisan ini dibuat (2022). Verifikasi daftar bahasa terbaru di dokumentasi resmi.

## Contoh skenario temuan

Bayangkan sebuah pull request menambahkan kode seperti ini:

```java
InputStream in = new FileInputStream(file);
String data = new String(in.readAllBytes());
in.close();
```

Reviewer manual mungkin melewatinya bila fokusnya di business logic. CodeGuru bisa menandai:

*   `FileInputStream` tidak ditutup bila `readAllBytes()` melempar exception (*resource leak*).
*   Pemakaian `new String(byte[])` tanpa charset eksplisit—hasilnya bisa beda antar JVM.

Perbaikannya memakai try-with-resources dan charset eksplisit:

```java
String data;
try (InputStream in = new FileInputStream(file)) {
    data = new String(in.readAllBytes(), StandardCharsets.UTF_8);
}
```

Perbedaan kecil begini yang ditangkap konsisten oleh tool, sedangkan manusia mudah lelah di review ke-50 hari itu.

## Mengintegrasikan ke alur kerja tim

1.  <mark>Mulai dari repo paling rawan bug</mark> — layanan dengan riwayat defect tinggi memberi nilai paling cepat.
2.  <mark>Jadikan temuan bahan diskusi</mark> — di standup atau retro, bahas pola yang berulang (misalnya semua tim lupa menutup resource).
3.  <mark>Samakan ekspektasi false positive</mark>—reviewer tetap memutuskan; temuan yang tidak relevan boleh di-resolve tanpa perubahan kode.
4.  <mark>Pantau tren</mark>—jumlah temuan per pull request yang menurun adalah sinyal kualitas kode membaik.
