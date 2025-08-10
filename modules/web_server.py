from flask import Flask, render_template_string, jsonify
import threading
import time
from datetime import datetime

class WebServer:
    def __init__(self):
        self.app = Flask(__name__)
        self.results = []
        self.setup_routes()
        self.server_thread = None
        
    def setup_routes(self):
        @self.app.route('/')
        def index():
            html_template = '''
            <!DOCTYPE html>
            <html>
            <head>
                <title>Screenshot Analysis Results</title>
                <meta http-equiv="refresh" content="5">
                <style>
                    body { 
                        font-family: Arial, sans-serif; 
                        margin: 20px; 
                        background-color: #f5f5f5; 
                    }
                    .result { 
                        background-color: white; 
                        padding: 20px; 
                        margin: 15px 0; 
                        border-radius: 8px; 
                        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
                    }
                    .image-info { 
                        font-weight: bold; 
                        color: #333; 
                        margin-bottom: 10px; 
                    }
                    .response { 
                        color: #444; 
                        line-height: 1.6;
                        white-space: pre-wrap;
                    }
                    .timestamp { 
                        color: #999; 
                        font-size: 0.9em; 
                        margin-bottom: 15px; 
                    }
                    h1 { 
                        color: #333; 
                        text-align: center; 
                    }
                    .no-results { 
                        text-align: center; 
                        color: #666; 
                        font-style: italic; 
                        margin: 50px 0;
                    }
                    .status {
                        text-align: center;
                        padding: 15px;
                        background-color: #e3f2fd;
                        border-radius: 8px;
                        margin-bottom: 20px;
                    }
                </style>
            </head>
            <body>
                <h1>📸 Screenshot AI Analysis</h1>
                <div class="status">
                    <p>🤖 Powered by Gemini 2.5 Pro | Auto-refresh every 5 seconds</p>
                    <p>Take a screenshot to see AI analysis results here</p>
                </div>
                
                {% if results %}
                    {% for result in results %}
                        <div class="result">
                            <div class="timestamp">{{ result.timestamp }}</div>
                            <div class="image-info">📁 {{ result.image_path }}</div>
                            <div class="response">{{ result.response }}</div>
                        </div>
                    {% endfor %}
                {% else %}
                    <div class="no-results">
                        <h3>🔍 No analysis results yet</h3>
                        <p>Screenshots will be automatically analyzed and displayed here</p>
                    </div>
                {% endif %}
            </body>
            </html>
            '''
            return render_template_string(html_template, results=self.results)
        
        @self.app.route('/api/results')
        def api_results():
            return jsonify(self.results)
    
    def add_result(self, image_path, response):
        result = {
            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'image_path': image_path,
            'response': response
        }
        self.results.insert(0, result)  # Add to beginning
        # Keep only last 10 results
        if len(self.results) > 10:
            self.results = self.results[:10]
    
    def start_server(self):
        if self.server_thread is None or not self.server_thread.is_alive():
            self.server_thread = threading.Thread(
                target=self._run_server, 
                daemon=True
            )
            self.server_thread.start()
            print("Web server started on http://localhost:8000")
    
    def _run_server(self):
        self.app.run(host='0.0.0.0', port=8000, debug=False, threaded=True)

# Global web server instance
web_server = WebServer()