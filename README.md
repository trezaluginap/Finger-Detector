# 🤚 Gesture Recognition System v2.0

Sistem pengenalan gerakan tangan yang telah ditingkatkan dengan algoritma deteksi yang lebih akurat, UI yang profesional, dan sistem logging yang komprehensif.

## ✨ Fitur Utama

### 🎯 Deteksi Gesture yang Akurat
- **Algoritma baru** dengan stabilization buffer untuk mengurangi noise
- **7 gesture yang didukung**: FIST, PEACE, POINT_UP, THUMBS_UP, OPEN_HAND, WAVE, POINT_SELF
- **Real-time detection** dengan performa tinggi

### 🖥️ UI Profesional
- **Header informasi** dengan FPS counter dan instruksi
- **Panel gesture** dengan informasi real-time
- **Status indicators** untuk monitoring sistem
- **Mirror effect** untuk pengalaman yang lebih natural

### 📝 Logging Komprehensif
- **Multi-level logging** (DEBUG, INFO, WARNING, ERROR)
- **File logging** dengan rotasi harian
- **Console output** untuk monitoring real-time
- **Performance tracking** dan statistik

### 🎵 Text-to-Speech
- **Async speech** tidak memblocking UI
- **Voice selection** prioritas Bahasa Indonesia
- **Error handling** dengan fallback ke print
- **Speech cooldown** untuk mencegah spam

## 🛠️ Instalasi

### 1. Clone Repository
```bash
git clone <repository-url>
cd gesture-recognition-v2
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Jalankan Aplikasi
```bash
python main.py
```

## 📁 Struktur Project

```
gesture-recognition-v2/
├── main.py                 # Entry point aplikasi
├── config.py              # Konfigurasi global
├── requirements.txt       # Dependencies
├── README.md              # Dokumentasi
├── utils/                 # Utilities
│   ├── __init__.py
│   └── logger.py          # Logging utility
├── app/                   # Main application
│   ├── __init__.py
│   ├── core/              # Core logic
│   │   ├── __init__.py
│   │   └── controller.py  # Main controller
│   ├── detection/         # Gesture detection
│   │   ├── __init__.py
│   │   ├── hand_tracker.py
│   │   └── gesture_map.py
│   ├── audio/             # Audio/TTS
│   │   ├── __init__.py
│   │   └── tts.py
│   └── ui/                # User interface
│       ├── __init__.py
│       └── ui_manager.py
├── logs/                  # Log files (auto-created)
└── screenshots/           # Screenshots (auto-created)
```

## 🎮 Kontrol Aplikasi

| Tombol | Fungsi |
|--------|---------|
| `ESC` | Keluar dari aplikasi |
| `SPACE` | Ambil screenshot |
| `R` | Reset speech cooldown |
| `S` | Stop speech yang sedang berjalan |

## 🤚 Gesture yang Didukung

| Gesture | Aksi | Deskripsi |
|---------|------|-----------|
| **FIST** | "Terima kasih banyak" | Kepal tangan |
| **PEACE** | "Hobi saya adalah..." | Dua jari (peace sign) |
| **POINT_UP** | "Perkenalkan, nama saya..." | Telunjuk menunjuk ke atas |
| **POINT_SELF** | "Saya [nama]" | Telunjuk menunjuk diri |
| **THUMBS_UP** | "Bagus sekali!" | Jempol ke atas |
| **OPEN_HAND** | "Sampai jumpa!" | Telapak tangan terbuka |
| **WAVE** | "Halo, apa kabar?" | Gerakan melambaikan tangan |

## ⚙️ Konfigurasi

Edit file `config.py` untuk menyesuaikan:

```python
# Informasi pengguna
USER_NAME = "Your Name"
USER_HOBBY = "your hobby"

# Pengaturan deteksi
DETECTION_CONFIDENCE = 0.8
TRACKING_CONFIDENCE = 0.7

# Pengaturan UI
WINDOW_WIDTH = 1280
WINDOW_HEIGHT = 720

# Cooldown speech (detik)
SPEECH_COOLDOWN = 3
```

## 🚀 Perbaikan dari Versi Sebelumnya

### ✅ Algoritma Deteksi
- ❌ **Sebelum**: Logika sederhana dengan hasil tidak konsisten
- ✅ **Sekarang**: Algoritma berbasis landmark dengan buffer stabilization

### ✅ User Interface
- ❌ **Sebelum**: Tampilan dasar tanpa informasi
- ✅ **Sekarang**: UI profesional dengan panel info dan status indicator

### ✅ Error Handling
- ❌ **Sebelum**: Tidak ada penanganan error
- ✅ **Sekarang**: Comprehensive error handling dan recovery

### ✅ Logging & Monitoring
- ❌ **Sebelum**: Tidak ada logging
- ✅ **Sekarang**: Multi-level logging dan performance monitoring

### ✅ Struktur Code
- ❌ **Sebelum**: Kode dalam satu file
- ✅ **Sekarang**: Modular architecture dengan separation of concerns

## 🔧 Troubleshooting

### Masalah Camera
- Pastikan camera tidak digunakan aplikasi lain
- Coba restart aplikasi
- Periksa izin camera di sistem

### Masalah Audio/TTS
- Install `pyttsx3`: `pip install pyttsx3`
- Jika TTS error, aplikasi akan fallback ke print

### Performance Issues
- Kurangi resolusi camera di `config.py`
- Tutup aplikasi lain yang menggunakan banyak resource

## 📊 Performance

- **Target FPS**: 30 FPS
- **Gesture Detection**: Real-time dengan buffer stabilization
- **Memory Usage**: Optimized untuk long-running sessions
- **CPU Usage**: Efisien dengan proper resource management

## 🤝 Kontribusi

Silakan buat issue atau pull request untuk:
- Bug fixes
- Feature enhancements
- Documentation improvements
- Performance optimizations

## 📄 Lisensi

Project ini menggunakan MIT License.

---

**Dibuat dengan ❤️ untuk pembelajaran dan pengembangan teknologi gesture recognition**