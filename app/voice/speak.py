# app/voice/speak.py
import pyttsx3
import logging
from threading import Lock
from concurrent.futures import ThreadPoolExecutor
from typing import Optional

class Speaker:
    """
    Text-to-Speech speaker yang stabil dengan dukungan antrian asynchronous.
    Setiap panggilan `say_async` akan masuk ke antrian dan diucapkan secara berurutan.
    """
    
    def __init__(self, rate: int = 180, volume: float = 1.0, voice_id: Optional[str] = None):
        """Inisialisasi TTS engine dan thread pool."""
        self.engine = None
        self._executor = None
        try:
            self.engine = pyttsx3.init()
            self._setup_engine(rate, volume, voice_id)
            self._lock = Lock()
            # Membuat satu worker thread untuk memastikan ucapan diproses satu per satu
            self._executor = ThreadPoolExecutor(max_workers=1, thread_name_prefix="TTS_Speaker")
            logging.info("Speaker (TTS) berhasil diinisialisasi.")
            
        except Exception as e:
            logging.error(f"Gagal menginisialisasi TTS engine: {e}")
            self.engine = None
    
    def _setup_engine(self, rate: int, volume: float, voice_id: Optional[str]):
        """Mengatur properti engine TTS."""
        if not self.engine:
            return
            
        self.engine.setProperty('rate', rate)
        self.engine.setProperty('volume', volume)
        
        if voice_id:
            for voice in self.engine.getProperty('voices'):
                if voice_id in voice.id:
                    self.engine.setProperty('voice', voice.id)
                    break
    
    def _speak_in_thread(self, text: str):
        """
        Fungsi ini dieksekusi di background thread.
        Fungsi ini bersifat 'blocking' di dalam thread-nya sendiri, tapi tidak di thread utama.
        """
        if not self.engine:
            return
            
        # Menggunakan lock untuk memastikan hanya satu operasi 'say' dan 'runAndWait' 
        # yang terjadi pada satu waktu, mencegah konflik pada engine.
        with self._lock:
            try:
                self.engine.say(text)
                self.engine.runAndWait()
            except Exception as e:
                logging.error(f"Error saat engine TTS berbicara: {e}")
    
    def say_async(self, text: str):
        """
        Mengucapkan teks secara asynchronous.
        Teks akan ditambahkan ke antrian dan diucapkan saat worker thread siap.
        """
        # Jangan proses jika tidak ada engine atau teks kosong
        if not self.engine or not self._executor or not text.strip():
            return
            
        # Kirim tugas untuk diucapkan ke worker thread
        self._executor.submit(self._speak_in_thread, text)
    
    def stop(self):
        """Menghentikan ucapan yang sedang berlangsung saat ini."""
        if self.engine:
            # Tidak perlu lock di sini karena stop() dari pyttsx3 sudah thread-safe
            self.engine.stop()
    
    def close(self):
        """
        Membersihkan resource dan memastikan semua ucapan di antrian selesai.
        """
        logging.info("Menutup Speaker (TTS)...")
        if self._executor:
            # wait=True memastikan semua tugas di antrian selesai sebelum lanjut
            self._executor.shutdown(wait=True)
        
        # Hentikan engine setelah semua tugas selesai
        if self.engine:
            self.engine.stop()

    # tambahan opsional
    def say_sync(self, text: str):
        """Mengucapkan teks secara synchronous (blocking)."""
        if not self.engine or not text.strip():
            return
        self._speak_in_thread(text)

    def get_available_voices(self) -> list:
        """Mendapatkan daftar suara yang tersedia."""
        if not self.engine: return []
        try:
            return [(v.id, v.name) for v in self.engine.getProperty('voices')]
        except Exception as e:
            logging.error(f"Error mengambil daftar suara: {e}")
            return []
