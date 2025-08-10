import os
import time
import threading
import subprocess
from PIL import Image, ImageGrab
from PyQt6.QtCore import QObject, pyqtSignal

try:
    import keyboard
    KEYBOARD_AVAILABLE = True
except ImportError:
    KEYBOARD_AVAILABLE = False

class HotkeyHandler(QObject):
    screenshot_triggered = pyqtSignal(str)
    
    def __init__(self):
        super().__init__()
        self.screenshot_dir = os.path.expanduser("~/Pictures/Screenshots")
        os.makedirs(self.screenshot_dir, exist_ok=True)
    
    def setup_hotkey(self):
        if not KEYBOARD_AVAILABLE:
            print("Keyboard library not available - hotkey disabled")
            return False
        
        try:
            def on_plus_pressed():
                print("+ key pressed! Taking screenshot...")
                threading.Thread(target=self.take_screenshot, daemon=True).start()
            
            keyboard.add_hotkey('+', on_plus_pressed)
            print("Hotkey registered: Press '+' to capture screenshot")
            return True
        except Exception as e:
            print(f"Could not register hotkey: {e}")
            return False
    
    def take_screenshot(self):
        try:
            # Generate filename
            timestamp = time.strftime("%Y%m%d_%H%M%S")
            filename = f"screenshot_{timestamp}.png"
            filepath = os.path.join(self.screenshot_dir, filename)
            
            # Try different screenshot methods, starting with the one that works best
            screenshot_success = False
            
            # Method 1: PIL ImageGrab (works best based on your system)
            try:
                print("Taking screenshot with PIL ImageGrab...")
                screenshot = ImageGrab.grab()
                
                # Verify the image isn't mostly black
                import numpy as np
                img_array = np.array(screenshot.convert('RGB'))
                mean_brightness = np.mean(img_array)
                
                if mean_brightness > 15:  # Good screenshot
                    screenshot.save(filepath)
                    screenshot_success = True
                    print(f"✅ Screenshot taken with PIL ImageGrab: {filepath} (brightness: {mean_brightness:.1f})")
                else:
                    print(f"⚠️ PIL ImageGrab produced dark image (brightness: {mean_brightness:.1f}), trying alternatives...")
                    
            except Exception as e:
                print(f"PIL ImageGrab failed: {e}")
            
            # Method 2: Try alternative methods if PIL failed or produced dark image
            if not screenshot_success:
                alternative_methods = [
                    {
                        'name': 'scrot',
                        'cmd': ['scrot', filepath],
                        'env': {**os.environ, 'DISPLAY': ':0'}
                    },
                    {
                        'name': 'maim',
                        'cmd': ['maim', filepath],
                        'env': None
                    },
                    {
                        'name': 'gnome-screenshot',
                        'cmd': ['gnome-screenshot', '-f', filepath, '--display=:0'],
                        'env': {**os.environ, 'DISPLAY': ':0'}
                    }
                ]
                
                for method in alternative_methods:
                    if screenshot_success:
                        break
                        
                    try:
                        print(f"Trying {method['name']}...")
                        result = subprocess.run(
                            method['cmd'], 
                            capture_output=True, 
                            text=True, 
                            timeout=10,
                            env=method['env']
                        )
                        
                        if result.returncode == 0 and os.path.exists(filepath):
                            # Verify image quality
                            try:
                                test_img = Image.open(filepath)
                                img_array = np.array(test_img.convert('RGB'))
                                mean_brightness = np.mean(img_array)
                                
                                if mean_brightness > 15:
                                    screenshot_success = True
                                    print(f"✅ Screenshot taken with {method['name']}: {filepath} (brightness: {mean_brightness:.1f})")
                                else:
                                    print(f"⚠️ {method['name']} produced dark image (brightness: {mean_brightness:.1f})")
                                    os.remove(filepath)  # Remove dark image
                                    
                            except Exception:
                                screenshot_success = True  # Assume it worked if we can't verify
                                print(f"✅ Screenshot taken with {method['name']}: {filepath}")
                        else:
                            print(f"❌ {method['name']} failed: {result.stderr}")
                            
                    except (subprocess.TimeoutExpired, FileNotFoundError) as e:
                        print(f"🚫 {method['name']} not available: {e}")
                    except Exception as e:
                        print(f"💥 {method['name']} error: {e}")
            
            # Final fallback: Use PIL even if dark (better than nothing)
            if not screenshot_success:
                try:
                    print("Using PIL ImageGrab as final fallback...")
                    screenshot = ImageGrab.grab()
                    screenshot.save(filepath)
                    screenshot_success = True
                    print(f"📸 Fallback screenshot saved: {filepath}")
                except Exception as e:
                    print(f"💥 Final fallback failed: {e}")
            
            if screenshot_success:
                # Emit signal for processing
                self.screenshot_triggered.emit(filepath)
            else:
                print("❌ All screenshot methods failed!")
                
        except Exception as e:
            print(f"💥 Critical error taking screenshot: {e}")

# Global hotkey handler instance
hotkey_handler = HotkeyHandler()