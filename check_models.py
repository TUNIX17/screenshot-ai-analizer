#!/usr/bin/env python3
"""
Script para verificar qué modelos Gemini están disponibles
"""
import google.generativeai as genai

# Configure Gemini
GEMINI_API_KEY = "AIzaSyAhKyR11PFQMcW88JwY-Sws8VzG3fnYc1E"
genai.configure(api_key=GEMINI_API_KEY)

print("🔍 Verificando modelos Gemini disponibles...")
print("=" * 50)

try:
    models = genai.list_models()
    
    gemini_models = []
    for model in models:
        if 'gemini' in model.name.lower():
            gemini_models.append(model)
    
    print(f"📋 Found {len(gemini_models)} Gemini models:")
    print()
    
    for model in gemini_models:
        name = model.name.replace('models/', '')
        print(f"✅ {name}")
        print(f"   📝 Display name: {model.display_name}")
        print(f"   🔧 Supported methods: {', '.join(model.supported_generation_methods)}")
        print()
    
    print("🎯 Looking for Gemini 2.5 models:")
    gemini_25_models = [m for m in gemini_models if '2.5' in m.name or '2.5' in m.display_name]
    
    if gemini_25_models:
        for model in gemini_25_models:
            name = model.name.replace('models/', '')
            print(f"🚀 FOUND: {name}")
    else:
        print("❌ No Gemini 2.5 models found")
        print("🔍 Available versions:")
        for model in gemini_models:
            if 'generateContent' in model.supported_generation_methods:
                name = model.name.replace('models/', '')
                print(f"   ✅ {name} (supports generateContent)")

except Exception as e:
    print(f"❌ Error: {e}")