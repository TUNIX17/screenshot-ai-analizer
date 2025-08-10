import google.generativeai as genai
import base64
from PyQt6.QtCore import QThread, pyqtSignal
from PIL import Image
from io import BytesIO

class Worker_Gemini(QThread):
    finished = pyqtSignal(str)
    error = pyqtSignal(str)
    
    def __init__(self, memory, api_key, model_id):
        super().__init__()
        self.memory = memory
        self.api_key = api_key
        self.model_id = model_id or "gemini-2.0-flash-exp"
        
    def run(self):
        try:
            # Configure Gemini
            genai.configure(api_key=self.api_key)
            model = genai.GenerativeModel(self.model_id)
            
            # Prepare the prompt and image
            if len(self.memory) == 1 and 'images' in self.memory[0]:
                # First message with image
                message = self.memory[0]
                image_path = message['images'][0]
                
                # Load image
                pil_image = Image.open(image_path)
                
                # Create enhanced prompt for question detection
                enhanced_prompt = f"""
                You are an expert at analyzing educational content and test questions.
                
                User request: {message['content']}
                
                Look at this image and identify ALL questions, problems, or tasks that require answers. This includes:
                - Written questions with question marks
                - Multiple choice questions (A, B, C, D)
                - Math problems and equations
                - Logic puzzles with images/diagrams
                - Visual pattern recognition tasks
                - Any instruction asking to solve, identify, or choose something
                
                Provide detailed answers for each question you find. If the user asks something specific, focus on that but also mention other questions you see in the image.
                """
                
                response = model.generate_content([enhanced_prompt, pil_image])
                
            else:
                # Follow-up conversation
                text_only_memory = []
                for msg in self.memory:
                    if isinstance(msg['content'], str):
                        text_only_memory.append(f"{msg['role']}: {msg['content']}")
                    elif isinstance(msg['content'], list):
                        # Extract text from content list
                        text_parts = [item['text'] for item in msg['content'] if item['type'] == 'text']
                        text_only_memory.append(f"{msg['role']}: {' '.join(text_parts)}")
                
                conversation = '\n'.join(text_only_memory)
                response = model.generate_content(conversation)
            
            self.finished.emit(response.text)
            
        except Exception as e:
            self.error.emit(str(e))