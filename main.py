# main.py
"""
Main entry point untuk Gesture Recognition System v2.0
"""

import cv2
import sys
import os
from app.core import Controller
from app.utils.logger import setup_logger

# Setup logger untuk main
logger = setup_logger(__name__)

def check_camera():
    """
    Check apakah camera tersedia
    
    Returns:
        cv2.VideoCapture object atau None jika gagal
    """
    try:
        logger.info("Checking camera availability...")
        
        # Try multiple camera indices
        for camera_index in range(3):
            # Gunakan backend berbeda untuk Windows agar lebih stabil
            cap = cv2.VideoCapture(camera_index, cv2.CAP_DSHOW)
            
            if cap.isOpened():
                # Test reading frame
                ret, frame = cap.read()
                if ret and frame is not None:
                    logger.info(f"Camera found at index {camera_index}")
                    # Set camera properties for better performance
                    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
                    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
                    cap.set(cv2.CAP_PROP_FPS, 30)
                    return cap
                else:
                    logger.warning(f"Camera index {camera_index} opened but no frame received")
                cap.release()
        
        logger.error("No working camera found")
        return None
        
    except Exception as e:
        logger.error(f"Error checking camera: {e}")
        return None
    
def create_directories():
    """
    Buat direktori yang diperlukan aplikasi
    """
    directories = ['logs', 'screenshots']
    
    for directory in directories:
        try:
            if not os.path.exists(directory):
                os.makedirs(directory)
                logger.info(f"Created directory: {directory}")
        except Exception as e:
            logger.error(f"Error creating directory {directory}: {e}")

def print_banner():
    """
    Print banner aplikasi
    """
    banner = """
    ╔══════════════════════════════════════════════════════════════╗
    ║                                                              ║
    ║        🤚 GESTURE RECOGNITION SYSTEM v2.0 🤚                 ║
    ║                                                              ║
    ║  Enhanced with:                                              ║
    ║  ✓ Improved gesture detection algorithm                      ║
    ║  ✓ Professional UI with real-time info                      ║
    ║  ✓ Comprehensive logging system                              ║
    ║  ✓ Performance monitoring                                    ║
    ║  ✓ Error handling & recovery                                 ║
    ║                                                              ║
    ║  Controls:                                                   ║
    ║  • ESC     : Exit application                                ║
    ║  • SPACE   : Take screenshot                                 ║
    ║  • R       : Reset speech cooldown                           ║
    ║  • S       : Stop current speech                             ║
    ║                                                              ║
    ║  Supported Gestures:                                         ║
    ║  • FIST      : "Terima kasih banyak"                        ║
    ║  • PEACE     : "Hobi saya adalah..."                        ║
    ║  • POINT_UP  : "Perkenalkan, nama saya..."                  ║
    ║  • THUMBS_UP : "Bagus sekali!"                              ║
    ║  • OPEN_HAND : "Sampai jumpa!"                              ║
    ║  • WAVE      : "Halo, apa kabar?"                           ║
    ║                                                              ║
    ╚══════════════════════════════════════════════════════════════╝
    """
    print(banner)

def main():
    """
    Main function
    """
    try:
        # Print banner
        print_banner()
        
        # Setup logging
        logger.info("=" * 60)
        logger.info("Starting Gesture Recognition System v2.0")
        logger.info("=" * 60)
        
        # Create necessary directories
        create_directories()
        
        # Check camera
        cap = check_camera()
        if cap is None:
            print("\n❌ Error: Tidak ada camera yang tersedia!")
            print("Pastikan camera terhubung dan tidak digunakan aplikasi lain.")
            logger.error("Application failed to start - no camera available")
            sys.exit(1)
        
        print("\n✅ Camera initialized successfully!")
        print("📱 Starting gesture recognition...")
        print("💡 Tip: Posisikan tangan Anda dalam jangkauan camera untuk deteksi optimal")
        
        # Initialize and run controller
        try:
            controller = Controller()
            controller.run(cap)
            
        finally:
            # Ensure camera is released
            if cap:
                cap.release()
        
    except KeyboardInterrupt:
        print("\n\n👋 Application interrupted by user")
        logger.info("Application terminated by user interrupt")
    except Exception as e:
        print(f"\n❌ Critical error: {e}")
        logger.critical(f"Critical error in main: {e}")
        sys.exit(1)
    finally:
        print("\n🔄 Cleaning up resources...")
        cv2.destroyAllWindows()
        print("✅ Application closed successfully!")
        logger.info("Application terminated successfully")

if __name__ == "__main__":
    main()