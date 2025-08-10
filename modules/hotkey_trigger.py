#!/usr/bin/env python3
"""
Simple trigger for screenshots without sudo
"""
import os
import time
from PIL import ImageGrab

def trigger_screenshot():
    """Function called by hotkey"""
    try:
        screenshot_dir = os.path.expanduser("~/Pictures/Screenshots")
        os.makedirs(screenshot_dir, exist_ok=True)
        
        timestamp = time.strftime("%Y%m%d_%H%M%S")
        filename = f"screenshot_{timestamp}.png"
        filepath = os.path.join(screenshot_dir, filename)
        
        screenshot = ImageGrab.grab()
        screenshot.save(filepath)
        
        print(f"📸 Screenshot saved: {filepath}")
        
        # Trigger processing via the main app
        # This could be improved with proper IPC
        
    except Exception as e:
        print(f"❌ Screenshot trigger error: {e}")

if __name__ == "__main__":
    trigger_screenshot()