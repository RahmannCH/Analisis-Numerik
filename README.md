<p align="center">
  <img src="docs/readme/readme-banner.svg" alt="Banner Analisis Numerik" width="100%" />
</p>

<h1 align="center">Analisis Numerik</h1>

<p align="center">
  <strong>Website akademik Flask dan Plotly untuk perhitungan numerik.</strong><br>
  <em>Aplikasi Python dengan modul numerik dan template web terpisah.</em>
</p>

<p align="center">
  <a href="https://analisis-numerik-three.vercel.app/"><strong>Buka Live Demo</strong></a> •
  <a href="#fitur-utama">Fitur</a> •
  <a href="#cara-memakai">Cara Memakai</a> •
  <a href="#menjalankan-lokal">Menjalankan Lokal</a> •
  <a href="#status-dan-batasan">Status dan Batasan</a>
</p>

## Tentang

Analisis Numerik adalah website akademik berbasis Flask dan Plotly. Logika perhitungannya dipisah ke package `numerik`, tampilan halamannya ada di `templates`, dan penjelasan tertulis project ada di `EXPLAIN.txt`. Repo ini berdiri sendiri dan bukan deployment Kelompok 3 DBD metode Selisih Tengah yang terpisah.

Demo publik berjalan di [analisis-numerik-three.vercel.app](https://analisis-numerik-three.vercel.app/).

## Visualisasi

![Tampilan Hero Form](docs/readme/01-hero-form.svg)

*Hero Form dari demo publik.*

![Tampilan Mobile](docs/readme/04-mobile.svg)

*Mobile dari demo publik.*

Screenshot asli dari demo publik, diurutkan dari layar utama ke layar pendukung.

## Fitur Utama

### 1. Aplikasi Web Flask

- `app.py` menjadi pintu masuk aplikasi web.
- Halaman disajikan dari folder `templates/`.

### 2. Modul Perhitungan Terpisah

- Package `numerik/` memisahkan logika hitung dari lapisan web.
- `EXPLAIN.txt` menjelaskan project dalam bentuk teks pendamping.

### 3. Visualisasi Plotly

- Grafik hasil perhitungan disajikan interaktif di browser memakai Plotly.
- Dependensi Python terdaftar di `requirements.txt`.

## Cara Memakai

1. Buka live demo.
2. Isi parameter perhitungan pada halaman yang tersedia.
3. Jalankan perhitungan dan baca hasil serta grafiknya.
4. Baca `EXPLAIN.txt` di repo untuk penjelasan tertulis metodenya.

## Teknologi

| Bagian | Teknologi | Kegunaan |
|---|---|---|
| Web | Flask | app.py dan templates |
| Grafik | Plotly | Visualisasi hasil di browser |
| Logika | Python | Package numerik |
| Deployment | Vercel | Domain analisis-numerik-three.vercel.app |

## Arsitektur

Lapisan web Flask menerima input dari template, package `numerik` menjalankan perhitungan, lalu hasilnya dikembalikan ke halaman untuk ditampilkan bersama grafik Plotly. Metode persis yang tersedia mengikuti isi package dan `EXPLAIN.txt`.

## Struktur Direktori

```text
Analisis-Numerik/
├── app.py             # Pintu masuk Flask
├── requirements.txt   # Dependensi Python
├── EXPLAIN.txt        # Penjelasan tertulis
├── numerik/           # Package logika perhitungan
└── templates/         # Template halaman
```

## Menjalankan Lokal

```bash
git clone https://github.com/RahmannCH/Analisis-Numerik.git
cd Analisis-Numerik
python -m venv .venv
pip install -r requirements.txt
python app.py
```

Alamat lokal mengikuti keluaran terminal Flask. Aktivasi virtual environment menyesuaikan sistem operasi yang dipakai.

## Status dan Batasan

- Status: website akademik dengan demo publik, dokumentasi metode mengikuti EXPLAIN.txt dan source.
- Repo ini bukan deployment Kelompok 3 DBD Selisih Tengah dan bukan repo Dengue yang kosong, ketiganya hal berbeda.
- Lisensi belum ditetapkan sampai kepemilikan dan konteks tugasnya dikonfirmasi.
- Folder __pycache__ di root adalah artefak Python, pembersihannya keputusan terpisah dari README ini.

## Lisensi

Belum ditetapkan. Konteks tugas dan kepemilikan bersama perlu dikonfirmasi sebelum lisensi apa pun dipasang.
