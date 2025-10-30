# app/detection/hand_tracker.py
"""
Hand tracking menggunakan MediaPipe dengan deteksi gesture yang lebih akurat
"""

import cv2
import mediapipe as mp
import numpy as np
from typing import Tuple, Optional
from .gesture_map import map_landmarks_to_gesture
from app.utils.logger import setup_logger
from config import DETECTION_CONFIDENCE, TRACKING_CONFIDENCE

logger = setup_logger(__name__)

class HandTracker:
    def __init__(self):
        """
        Inisialisasi hand tracker dengan MediaPipe
        """
        try:
            self.mp_hands = mp.solutions.hands
            self.hands = self.mp_hands.Hands(
                static_image_mode=False,
                max_num_hands=2,
                min_detection_confidence=DETECTION_CONFIDENCE,
                min_tracking_confidence=TRACKING_CONFIDENCE
            )
            self.mp_draw = mp.solutions.drawing_utils
            self.mp_draw_styles = mp.solutions.drawing_styles
            
            # Untuk gesture stability
            self.gesture_buffer = []
            self.buffer_size = 5
            
            logger.info("HandTracker initialized successfully")
            
        except Exception as e:
            logger.error(f"Error initializing HandTracker: {e}")
            raise

    def _stabilize_gesture(self, current_gesture: Optional[str]) -> Optional[str]:
        """
        Stabilkan gesture detection dengan buffer untuk mengurangi noise
        """
        if current_gesture:
            self.gesture_buffer.append(current_gesture)
        else:
            self.gesture_buffer.append(None)
        
        # Keep buffer size
        if len(self.gesture_buffer) > self.buffer_size:
            self.gesture_buffer.pop(0)
        
        # Return most common gesture in buffer
        if len(self.gesture_buffer) >= 3:
            valid_gestures = [g for g in self.gesture_buffer if g is not None]
            if valid_gestures:
                # Return most frequent gesture
                return max(set(valid_gestures), key=valid_gestures.count)
        
            return None
    
        def _draw_gesture_info(self, frame: np.ndarray, gesture: str, hand_landmarks, hand_number: int):
            """
            Gambar informasi gesture di frame
            """
            try:
                # Draw hand landmarks dengan style yang lebih baik
                self.mp_draw.draw_landmarks(
                    frame, 
                    hand_landmarks,
                    self.mp_hands.HAND_CONNECTIONS,
                    self.mp_draw_styles.get_default_hand_landmarks_style(),
                    self.mp_draw_styles.get_default_hand_connections_style()
                )
                
                # Draw gesture text
                if gesture:
                    # Get hand center untuk posisi text
                    landmarks = hand_landmarks.landmark
                    h, w, _ = frame.shape
                    
                    cx = int(np.mean([lm.x for lm in landmarks]) * w)
                    cy = int(np.mean([lm.y for lm in landmarks]) * h)
                    
                    # Background untuk text
                    text = f"Hand {hand_number}: {gesture}"
                    (text_w, _), _ = cv2.getTextSize(text, cv2.FONT_HERSHEY_SIMPLEX, 0.7, 2)
                    
                    cv2.rectangle(frame, 
                                (cx - text_w//2 - 10, cy - 40), 
                                (cx + text_w//2 + 10, cy - 10), 
                                (0, 0, 0), -1)
                    
                    cv2.putText(frame, text, 
                              (cx - text_w//2, cy - 20),
                              cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
                              
            except Exception as e:
                logger.error(f"Error drawing gesture info: {e}")

    def detect(self, frame: np.ndarray) -> Tuple[np.ndarray, Optional[str]]:
        """
        Deteksi tangan dan gesture dari frame
        
        Returns:
            Tuple[np.ndarray, Optional[str]]: Frame dengan annotations dan gesture terdeteksi
        """
        try:
            # Convert BGR to RGB
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            rgb_frame.flags.writeable = False
            
            # Process frame
            results = self.hands.process(rgb_frame)
            
            # Convert back to BGR
            rgb_frame.flags.writeable = True
            frame = cv2.cvtColor(rgb_frame, cv2.COLOR_RGB2BGR)
            
            detected_gesture = None
            
            if results.multi_hand_landmarks:
                logger.debug(f"Detected {len(results.multi_hand_landmarks)} hand(s)")
                
                for idx, hand_landmarks in enumerate(results.multi_hand_landmarks):
                    # Map landmarks to gesture
                    current_gesture = map_landmarks_to_gesture(hand_landmarks)
                    
                    if current_gesture:
                        # Stabilize gesture detection
                        stable_gesture = self._stabilize_gesture(current_gesture)
                        if stable_gesture:
                            detected_gesture = stable_gesture
                    
                    # Draw hand landmarks and gesture info
                    self._draw_gesture_info(frame, current_gesture, hand_landmarks, idx + 1)
            else:
                # No hands detected, add None to buffer
                self._stabilize_gesture(None)
            
            return frame, detected_gesture
            
        except Exception as e:
            logger.error(f"Error in hand detection: {e}")
            return frame, None

    def __del__(self):
        """
        Cleanup resources
        """
        try:
            if hasattr(self, 'hands'):
                self.hands.close()
            logger.info("HandTracker resources cleaned up")
        except Exception as e:
            logger.error(f"Error during cleanup: {e}")