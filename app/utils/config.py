"""
Configuration module untuk aplikasi finger gesture
"""

class Config:
    """Konfigurasi aplikasi"""
    
    def __init__(self):
        # Camera settings
        self.CAMERA_WIDTH = 1280
        self.CAMERA_HEIGHT = 720
        self.CAMERA_FPS = 30
        
        # Hand detection settings
        self.MAX_NUM_HANDS = 1
        self.DETECTION_CONFIDENCE = 0.7
        self.TRACKING_CONFIDENCE = 0.7
        
        # Gesture recognition settings
        self.STABLE_FRAMES = 10  # Number of frames for stability check
        self.COOLDOWN_SECONDS = 1.0  # Minimum time between gestures
        
        # Text-to-speech settings
        self.SPEECH_RATE = 180
        self.SPEECH_VOLUME = 1.0
        
        # UI settings
        self.DISPLAY_WIDTH = 1280
        self.DISPLAY_HEIGHT = 720