#!/usr/bin/env python3
"""
Script para probar diferentes métodos de captura de pantalla
Úsalo para ver cuál funciona mejor con tu navegador
"""

import os
import subprocess
import time
from PIL import ImageGrab

def test_screenshot_methods():
    test_dir = "test_screenshots"
    os.makedirs(test_dir, exist_ok=True)
    
    methods = [
        {
            'name': 'gnome-screenshot',
            'cmd': ['gnome-screenshot', '-f', f'{test_dir}/gnome-screenshot.png', '--display=:0'],
            'env': {**os.environ, 'DISPLAY': ':0'}
        },
        {
            'name': 'scrot',
            'cmd': ['scrot', f'{test_dir}/scrot.png'],
            'env': {**os.environ, 'DISPLAY': ':0'}
        },
        {
            'name': 'maim',
            'cmd': ['maim', f'{test_dir}/maim.png'],
            'env': None
        },
        {
            'name': 'import (ImageMagick)',
            'cmd': ['import', '-window', 'root', '-display', ':0', f'{test_dir}/import.png'],
            'env': {**os.environ, 'DISPLAY': ':0'}
        }
    ]
    
    print("🔍 Probando métodos de captura de pantalla...")
    print("=" * 50)
    
    for method in methods:
        print(f"\n📸 Probando {method['name']}...")
        try:
            result = subprocess.run(
                method['cmd'], 
                capture_output=True, 
                text=True, 
                timeout=10,
                env=method['env']
            )
            
            filename = method['cmd'][-1]  # Last argument is usually the filename
            
            if result.returncode == 0 and os.path.exists(filename):
                file_size = os.path.getsize(filename)
                print(f"✅ {method['name']}: OK ({file_size} bytes)")
                
                # Check if image is valid
                try:
                    from PIL import Image
                    img = Image.open(filename)
                    print(f"   📐 Dimensiones: {img.size}")
                    
                    # Check if image is mostly black (indicating capture failure)
                    import numpy as np
                    img_array = np.array(img.convert('RGB'))
                    mean_brightness = np.mean(img_array)
                    
                    if mean_brightness < 10:
                        print(f"   ⚠️  ADVERTENCIA: Imagen muy oscura (posible fallo)")
                    else:
                        print(f"   ✨ Brillo promedio: {mean_brightness:.1f}/255")
                        
                except Exception as e:
                    print(f"   ❌ Error verificando imagen: {e}")
                    
            else:
                print(f"❌ {method['name']}: FALLO")
                if result.stderr:
                    print(f"   Error: {result.stderr.strip()}")
                    
        except subprocess.TimeoutExpired:
            print(f"⏱️  {method['name']}: TIMEOUT")
        except FileNotFoundError:
            print(f"🚫 {method['name']}: NO DISPONIBLE")
        except Exception as e:
            print(f"💥 {method['name']}: ERROR - {e}")
    
    # Test PIL method
    print(f"\n📸 Probando PIL ImageGrab...")
    try:
        screenshot = ImageGrab.grab()
        pil_file = f'{test_dir}/pil_imagegrab.png'
        screenshot.save(pil_file)
        
        file_size = os.path.getsize(pil_file)
        print(f"✅ PIL ImageGrab: OK ({file_size} bytes)")
        print(f"   📐 Dimensiones: {screenshot.size}")
        
        # Check brightness
        import numpy as np
        img_array = np.array(screenshot.convert('RGB'))
        mean_brightness = np.mean(img_array)
        
        if mean_brightness < 10:
            print(f"   ⚠️  ADVERTENCIA: Imagen muy oscura (posible fallo)")
        else:
            print(f"   ✨ Brillo promedio: {mean_brightness:.1f}/255")
            
    except Exception as e:
        print(f"❌ PIL ImageGrab: ERROR - {e}")
    
    print("\n" + "=" * 50)
    print(f"📁 Capturas guardadas en: {os.path.abspath(test_dir)}")
    print("\n💡 Recomendaciones para Chrome:")
    print("   - Deshabilita aceleración por hardware en chrome://settings/system")
    print("   - Usa modo incógnito para probar")
    print("   - Evita páginas con DRM o contenido protegido")

if __name__ == "__main__":
    # Install numpy if not available
    try:
        import numpy
    except ImportError:
        print("Instalando numpy para análisis de imágenes...")
        subprocess.run(['pip', 'install', 'numpy'], check=True)
        import numpy
    
    test_screenshot_methods()