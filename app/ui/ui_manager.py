# app/ui/ui_manager.py
"""
UI Manager untuk mengelola tampilan aplikasi
"""

import cv2
import time
import numpy as np
from typing import Optional
from config import WINDOW_WIDTH, WINDOW_HEIGHT, FONT_SCALE, FONT_THICKNESS
from app.utils.logger import setup_logger

logger = setup_logger(__name__)

class UIManager:
    def __init__(self):
        """
        Inisialisasi UI Manager
        """
        self.window_name = "Gesture Recognition System"
        self.current_gesture = None
        self.current_action = None
        self.last_gesture_time = 0
        self.fps_counter = 0
        self.fps_timer = time.time()
        self.current_fps = 0
        
        logger.info("UI Manager initialized")
    
    def _calculate_fps(self):
        """
        Hitung FPS untuk display
        """
        self.fps_counter += 1
        current_time = time.time()
        
        if current_time - self.fps_timer >= 1.0:
            self.current_fps = self.fps_counter
            self.fps_counter = 0
            self.fps_timer = current_time
    
    def _draw_header(self, frame: np.ndarray):
        """
        Gambar header dengan informasi aplikasi
        """
        try:
            height, width = frame.shape[:2]
            
            # Background untuk header
            cv2.rectangle(frame, (0, 0), (width, 80), (50, 50, 50), -1)
            cv2.rectangle(frame, (0, 80), (width, 82), (255, 255, 255), 2)
            
            # Judul aplikasi
            title = "Gesture Recognition System v2.0"
            cv2.putText(frame, title, (20, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
            
            # FPS counter
            fps_text = f"FPS: {self.current_fps}"
            cv2.putText(frame, fps_text, (width - 120, 30),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
            
            # Instruksi
            instruction = "Tekan ESC untuk keluar, SPACE untuk screenshot"
            cv2.putText(frame, instruction, (20, 60),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)
                       
        except Exception as e:
            logger.error(f"Error drawing header: {e}")
    
    def _draw_gesture_panel(self, frame: np.ndarray):
        """
        Gambar panel informasi gesture
        """
        try:
            height, width = frame.shape[:2]
            panel_height = 150
            panel_y = height - panel_height
            
            # Background panel
            cv2.rectangle(frame, (0, panel_y), (width, height), (40, 40, 40), -1)
            cv2.rectangle(frame, (0, panel_y), (width, panel_y + 2), (255, 255, 255), 2)
            
            # Current gesture
            gesture_text = f"Gesture: {self.current_gesture if self.current_gesture else 'None'}"
            cv2.putText(frame, gesture_text, (20, panel_y + 40),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 0), 2)
            
            # Current action
            if self.current_action:
                # Split long text into multiple lines
                words = self.current_action.split()
                lines = []
                current_line = ""
                
                for word in words:
                    test_line = current_line + (" " if current_line else "") + word
                    if cv2.getTextSize(test_line, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)[0][0] < width - 40:
                        current_line = test_line
                    else:
                        if current_line:
                            lines.append(current_line)
                        current_line = word
                
                if current_line:
                    lines.append(current_line)
                
                # Draw lines
                for i, line in enumerate(lines[:2]):  # Max 2 lines
                    cv2.putText(frame, f"Action: {line}" if i == 0 else f"        {line}",
                               (20, panel_y + 70 + i * 25),
                               cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
            else:
                cv2.putText(frame, "Action: Waiting for gesture...", 
                           (20, panel_y + 70),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (128, 128, 128), 2)
            
            # Gesture list
            gesture_list = "Gestures: FIST | PEACE | POINT_UP | THUMBS_UP | OPEN_HAND | WAVE"
            cv2.putText(frame, gesture_list, (20, panel_y + 120),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.4, (200, 200, 200), 1)
                       
        except Exception as e:
            logger.error(f"Error drawing gesture panel: {e}")
    
    def _draw_status_indicators(self, frame: np.ndarray):
        """
        Gambar indikator status
        """
        try:
            height, width = frame.shape[:2]
            
            # Camera status (always active if we're here)
            cv2.circle(frame, (width - 30, 100), 8, (0, 255, 0), -1)
            cv2.putText(frame, "CAM", (width - 50, 120),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
            
            # Gesture detection status
            color = (0, 255, 0) if self.current_gesture else (128, 128, 128)
            cv2.circle(frame, (width - 30, 140), 8, color, -1)
            cv2.putText(frame, "GES", (width - 50, 160),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
                       
        except Exception as e:
            logger.error(f"Error drawing status indicators: {e}")
    
    def update_gesture_info(self, gesture: Optional[str], action: Optional[str]):
        """
        Update informasi gesture dan action
        """
        if gesture != self.current_gesture:
            self.current_gesture = gesture
            self.last_gesture_time = time.time()
            logger.info(f"Gesture updated: {gesture}")
        
        if action != self.current_action:
            self.current_action = action
            logger.info(f"Action updated: {action}")
    
    def render_frame(self, frame: np.ndarray) -> np.ndarray:
        """
        Render frame dengan UI elements
        
        Args:
            frame: Frame dari camera
            
        Returns:
            Frame dengan UI elements
        """
        try:
            # Calculate FPS
            self._calculate_fps()
            
            # Resize frame if needed
            height, width = frame.shape[:2]
            if width != WINDOW_WIDTH or height != WINDOW_HEIGHT:
                frame = cv2.resize(frame, (WINDOW_WIDTH, WINDOW_HEIGHT))
            
            # Flip frame horizontally untuk mirror effect
            frame = cv2.flip(frame, 1)
            
            # Draw UI elements
            self._draw_header(frame)
            self._draw_gesture_panel(frame)
            self._draw_status_indicators(frame)
            
            return frame
            
        except Exception as e:
            logger.error(f"Error rendering frame: {e}")
            return frame
    
    def show_frame(self, frame: np.ndarray) -> int:
        """
        Tampilkan frame di window
        
        Returns:
            Key code yang ditekan user
        """
        try:
            cv2.imshow(self.window_name, frame)
            return cv2.waitKey(1) & 0xFF
        except Exception as e:
            logger.error(f"Error showing frame: {e}")
            return -1
    
    def cleanup(self):
        """
        Cleanup UI resources
        """
        try:
            cv2.destroyAllWindows()
            logger.info("UI cleaned up")
        except Exception as e:
            logger.error(f"Error during UI cleanup: {e}")