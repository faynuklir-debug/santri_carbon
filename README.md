# Dashboard Pemantauan Metana (CH₄) & Aksi Hijau Pesantren

Aplikasi web interaktif berbasis **Streamlit** untuk memantau kadar metana (CH₄) di seluruh Indonesia, melihat faktor penyebabnya di daerah sendiri maupun wilayah tetangga, serta meninjau rekomendasi aksi hijau bagi pesantren.

## 1. Menjalankan di Komputer Lokal
Pastikan Python 3.9+ sudah terpasang, ekstrak file ZIP ini, lalu buka terminal di dalam folder `dashboard_streamlit_santri`:

```bash
pip install -r requirements.txt
streamlit run app.py
```

Browser akan otomatis membuka dashboard di `http://localhost:8501`.

## 2. Deploy Gratis ke Streamlit Community Cloud
1. Buat repositori baru di **GitHub** (publik atau privat).
2. Unggah **seluruh isi** folder `dashboard_streamlit_santri` (`app.py`, `requirements.txt`, `README.md`, `.gitignore`, `.streamlit/`, `assets/`, dan `data/`).
3. Buka [share.streamlit.io](https://share.streamlit.io), klik **Create app** → pilih repositori GitHub Anda → isi **Main file path** dengan `app.py` → klik **Deploy!**.

## Isi Paket
- `app.py` — aplikasi utama Streamlit
- `requirements.txt` — daftar pustaka (hanya `streamlit`)
- `.streamlit/config.toml` — tema warna hijau & pengaturan tampilan
- `assets/` — tampilan dashboard & pustaka peta
- `data/` — data peta, ringkasan provinsi, dan daftar pesantren terkompresi
