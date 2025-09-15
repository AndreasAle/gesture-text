
# Gesture → Text (Python, OpenCV, MediaPipe)

Demo sederhana: deteksi gesture tangan dan terjemahkan menjadi teks.
Default mapping:
- 1 jari (telunjuk) → **Halo**
- 2 jari (telunjuk + tengah) → **Nama Saya**
- 3 jari (telunjuk + tengah + manis) → **Waluyo**

## Instalasi
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
# source venv/bin/activate

pip install -r requirements.txt
```

## Menjalankan
```bash
python src/main.py
```
Tekan **ESC** untuk keluar.

## Kustomisasi
- Ubah teks di `src/gesture_map.py`
- Jika ingin menghitung kelingking/jempol juga, ubah logika di `src/utils.py` (fungsi `count_open_fingers`).

## Catatan
- Dwell & cooldown sudah diaktifkan agar tidak spam commit.
- TTS memakai `pyttsx3`. Matikan/nyalakan via `USE_TTS` di `src/main.py`.
