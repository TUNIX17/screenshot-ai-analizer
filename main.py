import sys
from PyQt6.QtWidgets import QApplication
from PyQt6.QtGui import QIcon
from modules.screenshot_watcher import ScreenshotWatcher
from modules.ui import ScreenshotAnalyzer
from modules.tray_icon import SystemTrayApp
from modules.hotkey_handler import hotkey_handler
from modules.web_server import web_server

def main():
    app = QApplication(sys.argv)
    app.setApplicationName("Screenshot LLM")
    app.setDesktopFileName("Screenshot_LLM")
    app.setWindowIcon(QIcon("icon.ico"))

    # Create the system tray icon
    tray_icon = QIcon("icon.ico")  # Ensure you have an icon.png in your project directory
    tray = SystemTrayApp(tray_icon)
    tray.setVisible(True)
    tray.show()

    # Start web server
    web_server.start_server()
    print("Web server started on http://localhost:8000")
    
    # Setup hotkey handler
    hotkey_success = hotkey_handler.setup_hotkey()
    
    # Setup screenshot watcher
    watcher = ScreenshotWatcher()

    def on_screenshot_detected(image_path):
        print(f"Screenshot detected: {image_path}")
        window = ScreenshotAnalyzer(image_path)
        window.show()

    watcher.screenshot_detected.connect(on_screenshot_detected)
    hotkey_handler.screenshot_triggered.connect(on_screenshot_detected)
    watcher.start()
    
    if hotkey_success:
        print("✅ App ready! Press '+' key to capture screenshots")
    else:
        print("⚠️  Hotkey disabled (requires sudo on Linux)")
    print("🌐 View results at http://localhost:8000")

    sys.exit(app.exec())

if __name__ == "__main__":
    import tkinter as tk
    from tkinter import messagebox

    root = tk.Tk()
    main()
    root.withdraw()
    messagebox.showinfo("Info", "Programe ended")
    root.mainloop()
