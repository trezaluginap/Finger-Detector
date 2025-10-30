# app/audio/tts.py
"""
Text-to-Speech module untuk mengkonversi text ke audio
"""

import threading
import time
from app.utils.logger import setup_logger

logger = setup_logger(__name__)

class Speaker:
    def __init__(self):
        """
        Dummy init (engine dibuat per speech)
        """
        self.is_speaking = False
        self._lock = threading.Lock()
        logger.info("Speaker initialized")

    def _create_engine(self):
        """
        Membuat engine baru setiap kali dipanggil
        """
        try:
            import pyttsx3
            engine = pyttsx3.init()

            # Set voice Indonesia kalau ada
            voices = engine.getProperty("voices")
            for voice in voices:
                if "indonesia" in voice.name.lower() or "id-id" in voice.id.lower():
                    engine.setProperty("voice", voice.id)
                    break


            # Rate dan volume
            engine.setProperty("rate", 170)
            engine.setProperty("volume", 1.0)
            return engine

        except Exception as e:
            logger.error(f"Gagal membuat TTS engine: {e}")
            return None

    def _speak_async(self, text: str):
        """
        Jalankan speech dalam thread terpisah
        """
        try:
            with self._lock:
                self.is_speaking = True
                engine = self._create_engine()

                if engine:
                    engine.say(text)
                    engine.runAndWait()
                    engine.stop()
                else:
                    print(f"[SPEECH]: {text}")
                    time.sleep(2)

                logger.info(f"Successfully spoke: '{text}'")

        except Exception as e:
            logger.error(f"Error during speech: {e}")
            print(f"[SPEECH ERROR - FALLBACK]: {text}")
        finally:
            self.is_speaking = False

    def say(self, text: str):
        """
        Ucapkan text (asynchronous, tidak blocking)
        """
        if not text:
            logger.warning("Empty text provided to TTS")
            return

        if self.is_speaking:
            logger.info("TTS sedang berbicara, request baru dilewati")
            return

        speech_thread = threading.Thread(target=self._speak_async, args=(text,))
        speech_thread.daemon = True
        speech_thread.start()
        logger.info(f"Started TTS for: '{text}'")

    def stop(self):
        """
        Karena engine dibuat per speech, stop hanya reset flag
        """
        self.is_speaking = False
        logger.info("TTS force-stopped")
