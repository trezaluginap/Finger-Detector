# app/core/controller.py
"""
Main Controller untuk mengatur alur aplikasi gesture recognition
"""

import cv2
import time
import os
from datetime import datetime

from app.audio import Speaker
from app.detection import HandTracker, get_gesture_action
from app.ui import UIManager
from config import SPEECH_COOLDOWN
from app.utils.logger import setup_logger

logger = setup_logger(__name__)


class Controller:
    def __init__(self):
        """
        Inisialisasi controller dengan semua komponen
        """
        try:
            self.speaker = Speaker()
            self.tracker = HandTracker()
            self.ui_manager = UIManager()

            # State management
            self.last_spoken_time = 0
            self.cooldown = SPEECH_COOLDOWN
            self.is_running = False
            self.screenshot_counter = 0
            self.last_gesture = None  # 🔑 simpan gesture terakhir

            # Performance monitoring
            self.frame_count = 0
            self.start_time = time.time()

            logger.info("Controller initialized successfully")

        except Exception as e:
            logger.error(f"Error initializing Controller: {e}")
            raise

    def _handle_gesture(self, gesture: str):
        """
        Handle detected gesture dengan cooldown
        """
        try:
            text = get_gesture_action(gesture)
            if text:
                now = time.time()
                # 🔑 izinkan gesture yang sama dipanggil lagi setelah cooldown
                if now - self.last_spoken_time > self.cooldown or gesture != self.last_gesture:
                    self.speaker.say(text)
                    self.last_spoken_time = now
                    self.last_gesture = gesture
                    logger.info(f"Gesture '{gesture}' executed with action: '{text}'")
                    return text
                else:
                    remaining = self.cooldown - (now - self.last_spoken_time)
                    logger.debug(f"Gesture in cooldown, {remaining:.1f}s remaining")
            return None

        except Exception as e:
            logger.error(f"Error handling gesture: {e}")
            return None

    def _handle_keyboard_input(self, key: int, frame) -> bool:
        """
        Handle keyboard input
        """
        try:
            if key == 27:  # ESC
                logger.info("ESC pressed, exiting...")
                return False
            elif key == ord(" "):  # SPACE for screenshot
                self._take_screenshot(frame)
            elif key == ord("r"):  # R for reset
                logger.info("Reset requested")
                self.last_spoken_time = 0
                self.last_gesture = None
            elif key == ord("s"):  # S for stop speech
                self.speaker.stop()
                logger.info("Speech stopped by user")

            return True

        except Exception as e:
            logger.error(f"Error handling keyboard input: {e}")
            return True

    def _take_screenshot(self, frame):
        """
        Ambil screenshot dari frame saat ini
        """
        try:
            if frame is None or frame.size == 0:
                logger.warning("Screenshot skipped: frame kosong")
                return

            if not os.path.exists("screenshots"):
                os.makedirs("screenshots")

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = (
                f"screenshots/gesture_screenshot_{timestamp}_{self.screenshot_counter:03d}.jpg"
            )

            cv2.imwrite(filename, frame)
            self.screenshot_counter += 1

            logger.info(f"Screenshot saved: {filename}")

        except Exception as e:
            logger.error(f"Error taking screenshot: {e}")

    def _log_performance_stats(self):
        """
        Log performance statistics
        """
        try:
            elapsed_time = time.time() - self.start_time
            avg_fps = self.frame_count / elapsed_time if elapsed_time > 0 else 0

            logger.info(
                f"Session stats - Frames: {self.frame_count}, "
                f"Time: {elapsed_time:.1f}s, Avg FPS: {avg_fps:.1f}"
            )

        except Exception as e:
            logger.error(f"Error logging performance stats: {e}")

    def run(self, cap: cv2.VideoCapture):
        """
        Main loop aplikasi
        """
        logger.info("Starting gesture recognition system...")

        try:
            self.is_running = True
            current_action = None

            while self.is_running:
                ret, frame = cap.read()

                # Validasi kamera
                if not ret or frame is None or frame.size == 0:
                    logger.warning("Frame kosong / kamera gagal, mencoba lagi...")
                    time.sleep(0.1)
                    continue

                self.frame_count += 1

                # Proses deteksi tangan
                try:
                    processed_frame, gesture = self.tracker.detect(frame)
                except Exception as e:
                    logger.error(f"Error during hand tracking: {e}")
                    continue

                # Handle gesture
                if gesture:
                    action = self._handle_gesture(gesture)
                    if action:
                        current_action = action

                # Update UI
                try:
                    self.ui_manager.update_gesture_info(gesture, current_action)
                    final_frame = self.ui_manager.render_frame(processed_frame)

                    key = self.ui_manager.show_frame(final_frame)
                    if not self._handle_keyboard_input(key, final_frame):
                        break
                except Exception as e:
                    logger.error(f"UI error: {e}")
                    continue

                # Log performance setiap 1000 frames
                if self.frame_count % 1000 == 0:
                    self._log_performance_stats()

        except KeyboardInterrupt:
            logger.info("Application interrupted by user")
        except Exception as e:
            logger.error(f"Error in main loop: {e}")
        finally:
            self._cleanup()

    def _cleanup(self):
        """
        Cleanup semua resources
        """
        try:
            logger.info("Cleaning up resources...")

            self.is_running = False

            self._log_performance_stats()

            if hasattr(self, "speaker"):
                self.speaker.stop()

            if hasattr(self, "ui_manager"):
                self.ui_manager.cleanup()

            logger.info("Cleanup completed successfully")

        except Exception as e:
            logger.error(f"Error during cleanup: {e}")

    def __del__(self):
        try:
            self._cleanup()
        except:
            pass
