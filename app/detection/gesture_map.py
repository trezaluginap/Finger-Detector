# app/detection/gesture_map.py
"""
Modul untuk mapping gesture ke aksi berdasarkan landmark tangan
"""

import math
from typing import Optional
from config import USER_NAME, USER_HOBBY
from app.utils.logger import setup_logger

logger = setup_logger(__name__)

# Daftar mapping gesture ke kalimat
GESTURE_ACTIONS = {
    "WAVE": "Hello, how are you?",
    "POINT_UP": f"allow me to introduce myself, my name is {USER_NAME}",
    "POINT_SELF": f"Saya {USER_NAME}",
    "PEACE": f"My Hobby Is {USER_HOBBY}",
    "FIST": "Thank u very much!",
    "THUMBS_UP": "Good Job!",
    "OPEN_HAND": "See you later!",
}

def calculate_distance(point1, point2):
    """Hitung jarak euclidean antara dua titik"""
    return math.sqrt((point1.x - point2.x)**2 + (point1.y - point2.y)**2)

def is_finger_up(landmarks, finger_tip_id, finger_pip_id):
    """Cek apakah jari dalam posisi terangkat"""
    tip = landmarks.landmark[finger_tip_id]
    pip = landmarks.landmark[finger_pip_id]
    return tip.y < pip.y

def is_thumb_up(landmarks):
    """Cek apakah thumb dalam posisi terangkat (khusus untuk thumb)"""
    thumb_tip = landmarks.landmark[4]
    thumb_ip = landmarks.landmark[3]
    return thumb_tip.x > thumb_ip.x  # Thumb berbeda orientasi

def map_landmarks_to_gesture(hand_landmarks) -> Optional[str]:
    """
    Map hand landmarks ke gesture dengan algoritma yang lebih akurat
    """
    try:
        # Definisi ID landmark untuk ujung jari dan joint
        THUMB_TIP, THUMB_IP = 4, 3
        INDEX_TIP, INDEX_PIP = 8, 6
        MIDDLE_TIP, MIDDLE_PIP = 12, 10
        RING_TIP, RING_PIP = 16, 14
        PINKY_TIP, PINKY_PIP = 20, 18
        
        # Cek status setiap jari
        thumb_up = is_thumb_up(hand_landmarks)
        index_up = is_finger_up(hand_landmarks, INDEX_TIP, INDEX_PIP)
        middle_up = is_finger_up(hand_landmarks, MIDDLE_TIP, MIDDLE_PIP)
        ring_up = is_finger_up(hand_landmarks, RING_TIP, RING_PIP)
        pinky_up = is_finger_up(hand_landmarks, PINKY_TIP, PINKY_PIP)
        
        fingers_up = [thumb_up, index_up, middle_up, ring_up, pinky_up]
        total_fingers_up = sum(fingers_up)
        
        logger.debug(f"Fingers up: {fingers_up}, Total: {total_fingers_up}")
        
        # Deteksi gesture berdasarkan kombinasi jari
        if total_fingers_up == 0:
            return "FIST"
        elif total_fingers_up == 5:
            return "OPEN_HAND"
        elif fingers_up == [True, False, False, False, False]:
            return "THUMBS_UP"
        elif fingers_up == [False, True, False, False, False]:
            # Cek apakah pointing up atau pointing self
            index_tip = hand_landmarks.landmark[INDEX_TIP]
            wrist = hand_landmarks.landmark[0]
            if index_tip.y < wrist.y - 0.1:  # Pointing up
                return "POINT_UP"
            else:
                return "POINT_SELF"
        elif fingers_up == [False, True, True, False, False]:
            return "PEACE"
        elif total_fingers_up >= 3:
            # Deteksi wave berdasarkan gerakan lateral
            return "WAVE"
        
        return None
        
    except Exception as e:
        logger.error(f"Error dalam gesture mapping: {e}")
        return None

def get_gesture_action(gesture: str) -> Optional[str]:
    """
    Mendapatkan aksi/kalimat dari gesture
    """
    action = GESTURE_ACTIONS.get(gesture)
    if action:
        logger.info(f"Gesture '{gesture}' mapped to: '{action}'")
    return action