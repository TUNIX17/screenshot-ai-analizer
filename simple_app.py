#!/usr/bin/env python3
"""
Versión simplificada que funciona sin sudo
"""
import os
import sys
import time
import threading
import base64
from datetime import datetime
from io import BytesIO

# Add modules directory to Python path
current_dir = os.path.dirname(os.path.abspath(__file__))
modules_dir = os.path.join(current_dir, 'modules')
sys.path.insert(0, modules_dir)

# Standard imports
from PIL import ImageGrab, Image
from flask import Flask, render_template_string
import google.generativeai as genai
import keyboard

# Configure Gemini
GEMINI_API_KEY = "AIzaSyAhKyR11PFQMcW88JwY-Sws8VzG3fnYc1E"
genai.configure(api_key=GEMINI_API_KEY)

class SimpleScreenshotApp:
    def __init__(self):
        self.screenshot_dir = os.path.expanduser("~/Pictures/Screenshots")
        os.makedirs(self.screenshot_dir, exist_ok=True)
        self.results = []
        self.model = genai.GenerativeModel('gemini-2.5-pro-exp')
        self.setup_web_server()
    
    def setup_web_server(self):
        self.app = Flask(__name__)
        
        @self.app.route('/')
        def index():
            html = '''
            <!DOCTYPE html>
            <html>
            <head>
                <title>Screenshot AI Analysis</title>
                <meta http-equiv="refresh" content="5">
                <style>
                    body { font-family: 'Segoe UI', Arial, sans-serif; margin: 20px; background: #f0f2f5; }
                    
                    .result { 
                        background: linear-gradient(135deg, #ffffff 0%, #f8f9ff 100%); 
                        padding: 25px; margin: 20px 0; border-radius: 12px; 
                        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
                        border-left: 5px solid #007bff;
                    }
                    
                    .timestamp { 
                        color: #666; font-size: 0.9em; margin-bottom: 20px; 
                        background: #e3f2fd; padding: 8px 12px; border-radius: 20px; 
                        display: inline-block; font-weight: 500;
                    }
                    
                    .answer { 
                        color: #2c3e50; 
                        font-size: 16px; 
                        line-height: 1.8; 
                        margin: 15px 0;
                        background: #f8f9fa;
                        padding: 20px;
                        border-radius: 8px;
                        border-left: 4px solid #28a745;
                        white-space: pre-wrap;
                    }
                    
                    /* RESPUESTA FINAL SUPER VISIBLE */
                    .answer h1 { 
                        background: linear-gradient(135deg, #ff4757 0%, #ff3742 100%);
                        color: white;
                        padding: 20px;
                        border-radius: 10px;
                        font-size: 28px;
                        font-weight: 900;
                        text-align: center;
                        margin: 20px 0;
                        box-shadow: 0 4px 15px rgba(255,71,87,0.4);
                        text-transform: uppercase;
                    }
                    
                    /* Estilos para markdown en respuestas */
                    .answer strong { color: #d63384; font-weight: 700; font-size: 18px; }
                    .answer h3 { color: #495057; border-bottom: 2px solid #dee2e6; padding-bottom: 5px; }
                    .answer ul { margin: 10px 0; }
                    .answer li { margin: 8px 0; color: #495057; }
                    
                    /* Destacar respuestas múltiple choice */
                    .answer h1:contains("A)"), 
                    .answer h1:contains("B)"), 
                    .answer h1:contains("C)"), 
                    .answer h1:contains("D)") {
                        background: linear-gradient(135deg, #2ecc71 0%, #27ae60 100%);
                        font-size: 32px;
                    }
                    
                    /* HEADER FIJO CON BOTÓN AL LADO */
                    .header-container {
                        display: flex;
                        align-items: center;
                        justify-content: space-between;
                        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                        color: white;
                        padding: 15px 25px;
                        border-radius: 15px;
                        margin-bottom: 20px;
                        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
                        position: sticky;
                        top: 10px;
                        z-index: 1000;
                    }
                    
                    .header-container h1 { 
                        color: white; 
                        margin: 0; 
                        font-size: 1.8em; 
                        flex-grow: 1;
                    }
                    
                    .capture-btn { 
                        padding: 15px 25px; 
                        font-size: 18px; font-weight: 700;
                        background: linear-gradient(135deg, #ff4757 0%, #ff3742 100%); 
                        color: white; border: none; border-radius: 10px; 
                        cursor: pointer; text-decoration: none;
                        transition: all 0.3s ease;
                        box-shadow: 0 4px 15px rgba(255,71,87,0.4);
                        min-height: 60px;
                        min-width: 200px;
                        touch-action: manipulation;
                        margin-left: 20px;
                        white-space: nowrap;
                    }
                    .capture-btn:hover, .capture-btn:active { 
                        transform: scale(1.05);
                        box-shadow: 0 6px 20px rgba(255,71,87,0.6);
                        background: linear-gradient(135deg, #ff3742 0%, #ff2733 100%);
                    }
                    
                    .status { 
                        text-align: center; padding: 20px; 
                        background: linear-gradient(135deg, #e3f2fd 0%, #f3e5f5 100%); 
                        border-radius: 12px; margin: 25px 0;
                        border: 2px solid #007bff;
                    }
                    
                    .status h2 {
                        color: #1565c0;
                        margin-top: 0;
                    }
                    
                    .hotkey-info {
                        background: #fff3cd;
                        border: 2px solid #ffc107;
                        border-radius: 8px;
                        padding: 15px;
                        margin: 15px 0;
                        text-align: center;
                        font-weight: 600;
                        color: #856404;
                    }
                    
                    /* Tablet Optimization */
                    @media (max-width: 768px) {
                        body { margin: 10px; }
                        .result { padding: 20px; margin: 15px 0; }
                        .answer { font-size: 18px; padding: 20px; line-height: 1.9; }
                        
                        .header-container {
                            flex-direction: column;
                            text-align: center;
                            padding: 20px;
                        }
                        .header-container h1 { 
                            font-size: 1.5em; 
                            margin-bottom: 15px;
                        }
                        .capture-btn { 
                            font-size: 20px; 
                            padding: 20px 30px; 
                            min-height: 70px;
                            margin: 0;
                            min-width: 250px;
                        }
                        .status { padding: 20px; margin: 20px 0; }
                        .hotkey-info { 
                            padding: 15px; 
                            font-size: 14px; 
                            margin: 15px 0; 
                        }
                    }
                    
                    /* Large tablet/small desktop */
                    @media (min-width: 769px) and (max-width: 1024px) {
                        .header-container h1 { font-size: 1.6em; }
                        .capture-btn { 
                            font-size: 20px; 
                            padding: 18px 30px; 
                            min-height: 65px;
                            min-width: 220px;
                        }
                        .answer { font-size: 17px; }
                    }
                </style>
            </head>
            <body>
                <!-- HEADER FIJO CON BOTÓN SIEMPRE VISIBLE -->
                <div class="header-container">
                    <h1>📸 Screenshot AI Analyzer</h1>
                    <a href="/capture" class="capture-btn">📸 CAPTURAR</a>
                </div>
                
                <!-- RESPUESTAS APARECEN PRIMERO - SIN SCROLL -->
                {% if results %}
                    {% for result in results %}
                    <div class="result">
                        <div class="timestamp">📅 {{ result.timestamp }}</div>
                        <div class="answer">{{ result.response }}</div>
                    </div>
                    {% endfor %}
                {% endif %}
                
                <div class="status">
                    <h2>🚀 Líder de Transformación Digital - Asistente IA</h2>
                    <p>🤖 Powered by Gemini 2.5 Pro | Auto-refresh every 5 seconds</p>
                    <div class="hotkey-info">
                        📱 Usa desde tablet para máxima comodidad y compatibilidad
                    </div>
                </div>
                
                {% if not results %}
                    <div style="text-align: center; color: #666; font-style: italic; margin: 30px 0; 
                               background: white; padding: 30px; border-radius: 12px; 
                               box-shadow: 0 4px 12px rgba(0,0,0,0.1);">
                        <h3>🔍 Sin resultados de análisis aún</h3>
                        <p>Captura una pantalla para ver el análisis de IA aquí</p>
                        <p style="color: #007bff; font-weight: 600;">
                            ⚡ Inteligencia específica: Lógica, Técnica y Liderazgo Digital
                        </p>
                    </div>
                {% endif %}
            </body>
            </html>
            '''
            return render_template_string(html, results=self.results)
        
        @self.app.route('/capture')
        def capture():
            threading.Thread(target=self.process_screenshot, daemon=True).start()
            return '''
            <html>
            <head><meta http-equiv="refresh" content="3;url=/"></head>
            <body style="font-family: Arial; text-align: center; margin: 50px;">
                <h2>📸 Taking screenshot...</h2>
                <p>Analyzing with Gemini AI...</p>
                <p><a href="/">← Back to results</a></p>
            </body>
            </html>
            '''
    
    def take_screenshot(self):
        try:
            timestamp = time.strftime("%Y%m%d_%H%M%S")
            filename = f"screenshot_{timestamp}.png"
            filepath = os.path.join(self.screenshot_dir, filename)
            
            print("📸 Taking screenshot...")
            screenshot = ImageGrab.grab()
            screenshot.save(filepath)
            
            print(f"✅ Screenshot saved: {filepath}")
            return filepath
            
        except Exception as e:
            print(f"❌ Screenshot error: {e}")
            return None
    
    def analyze_image(self, image_path):
        try:
            print("🤖 Analyzing image with Gemini...")
            
            # Load and encode image
            pil_image = Image.open(image_path)
            
            prompt = """
            Analiza esta captura y clasifica el tipo de pregunta para dar la respuesta correcta:
            
            🔍 **TIPOS DE PREGUNTAS:**
            1. **LÓGICA/FIGURAS:** Patrones, secuencias, figuras geométricas, razonamiento espacial
            2. **TÉCNICA/CONOCIMIENTO:** Matemática, ciencia, tecnología, hechos
            3. **LIDERAZGO/PERSONALIDAD:** Comportamiento, situaciones laborales, gestión de equipos
            
            🎯 **FORMATO DE RESPUESTA:**
            
            # 🚨 RESPUESTA: [RESPUESTA FINAL MUY CLARA]
            
            **Pregunta detectada:** [texto exacto de la pregunta]
            
            **Razonamiento:**
            [Explicación paso a paso solo si es necesario]
            
            ---
            
            📋 **REGLAS ESPECÍFICAS:**
            
            **Para LÓGICA/FIGURAS:**
            - Analiza patrones, formas, rotaciones, secuencias
            - Da la respuesta lógica correcta (A, B, C, D, etc.)
            - Explica brevemente el patrón encontrado
            
            **Para TÉCNICA/CONOCIMIENTO:**
            - Da la respuesta factual correcta
            - Breve explicación si es complejo
            
            **Para LIDERAZGO/PERSONALIDAD:**
            - Responde desde perspectiva de LÍDER DE TRANSFORMACIÓN DIGITAL
            - Destaca: visión digital, gestión del cambio, innovación, liderazgo técnico
            - Mantén autenticidad pero enfoque profesional
            
            ⚡ **LA RESPUESTA DEBE IR PRIMERO, SIEMPRE EN NEGRITAS GIGANTES**
            """
            
            response = self.model.generate_content([prompt, pil_image])
            return response.text
            
        except Exception as e:
            error_msg = f"Error analyzing image: {str(e)}"
            print(f"❌ {error_msg}")
            return error_msg
    
    def process_screenshot(self):
        filepath = self.take_screenshot()
        if filepath:
            response = self.analyze_image(filepath)
            
            result = {
                'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                'image_path': filepath,
                'response': response
            }
            
            self.results.insert(0, result)
            if len(self.results) > 10:
                self.results = self.results[:10]
            
            print("✅ Analysis complete!")
            print(f"🌐 View at http://localhost:8000")
    
    def setup_hotkey(self):
        # Hotkey disabled - using tablet interface instead
        print("📱 Hotkey disabled - optimized for tablet usage")
        print("💡 Use the web interface at http://localhost:8000")
        return False
    
    def run(self):
        print("🤖 Simple Screenshot AI Analyzer")
        print("=" * 40)
        
        # Setup hotkey
        hotkey_ok = self.setup_hotkey()
        
        # Start web server
        def run_server():
            self.app.run(host='0.0.0.0', port=8000, debug=False, threaded=True)
        
        server_thread = threading.Thread(target=run_server, daemon=True)
        server_thread.start()
        
        print("🌐 Web server started: http://localhost:8000")
        print("📱 Optimized for tablet usage!")
        print("🎯 Perfect for job interviews and assessments")
        print("🖱️  Click 'CAPTURAR PANTALLA' from your tablet")
        print("🛑 Press Ctrl+C to quit")
        print("=" * 40)
        
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\n👋 Goodbye!")

if __name__ == "__main__":
    app = SimpleScreenshotApp()
    app.run()