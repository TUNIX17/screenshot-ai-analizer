#!/usr/bin/env python3
"""
Versión que funciona sin sudo, usando un método alternativo para el hotkey global
"""
import sys
import os
import threading
import time
from PIL import ImageGrab
import subprocess

# Add current directory to path
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)
sys.path.insert(0, os.path.join(current_dir, 'modules'))

# Import modules
from modules.web_server import web_server
from modules.ui import ScreenshotAnalyzer
from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import QTimer

class SimpleHotkeyHandler:
    def __init__(self):
        self.screenshot_dir = os.path.expanduser("~/Pictures/Screenshots")
        os.makedirs(self.screenshot_dir, exist_ok=True)
        self.running = True
        
    def take_screenshot(self):
        """Take screenshot using the user's display context"""
        try:
            timestamp = time.strftime("%Y%m%d_%H%M%S")
            filename = f"screenshot_{timestamp}.png"
            filepath = os.path.join(self.screenshot_dir, filename)
            
            print("📸 Taking screenshot...")
            
            # Use PIL ImageGrab with proper user context
            screenshot = ImageGrab.grab()
            screenshot.save(filepath)
            
            print(f"✅ Screenshot saved: {filepath}")
            
            # Process with AI
            window = ScreenshotAnalyzer(filepath)
            window.show()
            
            return filepath
            
        except Exception as e:
            print(f"❌ Screenshot error: {e}")
            return None
    
    def check_for_keypress(self):
        """Simple keypress detection using xinput"""
        print("🔍 Monitoring for screenshot triggers...")
        print("💡 Tip: Use Ctrl+Alt+S to take screenshots")
        
        # Try to setup a simple key monitor using xbindkeys if available
        try:
            # Create a temporary xbindkeys config
            config_content = '''
"python3 -c 'import sys; sys.path.insert(0, \\"''' + os.path.dirname(__file__) + '''/modules\\"); from hotkey_trigger import trigger_screenshot; trigger_screenshot()'" 
  control+alt + s
'''
            
            config_path = os.path.expanduser("~/.xbindkeysrc_screenshot")
            with open(config_path, 'w') as f:
                f.write(config_content)
            
            # Try to start xbindkeys
            result = subprocess.run(['which', 'xbindkeys'], capture_output=True)
            if result.returncode == 0:
                subprocess.run(['xbindkeys', '-f', config_path], check=False)
                print("✅ Hotkey setup: Press Ctrl+Alt+S to take screenshot")
            else:
                print("⚠️  xbindkeys not available")
                
        except Exception as e:
            print(f"⚠️  Advanced hotkey setup failed: {e}")

def main():
    app = QApplication(sys.argv)
    app.setApplicationName("Screenshot LLM")
    
    print("🤖 Screenshot AI Analyzer with Gemini 2.5 Pro")
    print("=" * 50)
    
    # Start web server
    web_server.start_server()
    print("🌐 Web server started on http://localhost:8000")
    
    # Setup simple hotkey handler
    handler = SimpleHotkeyHandler()
    
    # Create a timer to periodically take screenshots for demo
    def demo_screenshot():
        print("\n📸 Demo: Taking screenshot in 3 seconds...")
        time.sleep(3)
        handler.take_screenshot()
    
    # Start demo screenshot in a separate thread
    demo_thread = threading.Thread(target=demo_screenshot, daemon=True)
    demo_thread.start()
    
    # Try to setup hotkeys
    handler.check_for_keypress()
    
    print("\n✨ App ready!")
    print("🌐 View results at http://localhost:8000")
    print("📸 Demo screenshot will be taken automatically")
    print("💡 Or use Ctrl+Alt+S if available")
    print("🛑 Press Ctrl+C to quit")
    
    # Keep app running
    try:
        app.exec()
    except KeyboardInterrupt:
        print("\n👋 Shutting down...")

if __name__ == "__main__":
    main()