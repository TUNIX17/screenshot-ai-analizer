# 🪟 Instrucciones para Windows

## 📋 **Instalación y Configuración**

### ✅ **Prerequisitos**
- **Python 3.7+** instalado: [Descargar aquí](https://www.python.org/downloads/)
- **Git** instalado: [Descargar aquí](https://git-scm.com/download/win)
- **Conexión a internet** para la API de Gemini

### 🚀 **Paso a Paso**

#### 1️⃣ **Clonar el repositorio**
```bash
git clone https://github.com/tunixlabs/screenshot-ai-analyzer.git
cd screenshot-ai-analyzer
```

#### 2️⃣ **Crear entorno virtual**
```bash
python -m venv venv
```

#### 3️⃣ **Activar entorno virtual (IMPORTANTE)**
```bash
venv\Scripts\activate.bat
```
⚠️ **Nota**: En Windows usa `\` (backslash) y `.bat`, NO forward slash como Linux.

#### 4️⃣ **Instalar dependencias**
```bash
pip install -r requirements.txt
```

#### 5️⃣ **Ejecutar la aplicación**
```bash
python clean_app.py
```

## 🎯 **Uso desde Tablet**

### 📱 **Configuración**
1. **En tu PC Windows**: Ejecuta los pasos anteriores
2. **Encuentra tu IP**: 
   - Abre CMD: `ipconfig`
   - Busca tu IP local (ej: `192.168.1.100`)
3. **En tu tablet**: Abre navegador y ve a `http://192.168.1.100:8000`

### 🖱️ **Flujo de trabajo**
1. **PC**: Pantalla con preguntas de examen
2. **Tablet**: Toca "📸 CAPTURAR" 
3. **Resultado**: Respuestas aparecen automáticamente en 3-5 segundos

## ⚡ **Comando Rápido (Todo en uno)**
```bash
# Copia y pega todo esto en PowerShell/CMD
python -m venv venv && venv\Scripts\activate.bat && pip install -r requirements.txt && python clean_app.py
```

## 🔧 **Solución de Problemas**

### ❌ **Error: 'python' no reconocido**
**Solución**: Reinstala Python y marca "Add to PATH" durante instalación.

### ❌ **Error: No se puede activar venv**
```bash
# Si activate.bat no funciona, prueba:
venv\Scripts\activate
# o
venv\Scripts\Activate.ps1
```

### ❌ **Error: pip install falla**
```bash
# Actualiza pip primero:
python -m pip install --upgrade pip
```

### ❌ **Error: Gemini API**
- Verifica conexión a internet
- La API key ya está incluida y configurada

## 🎮 **Características**

### 🧠 **Inteligencia por tipo de pregunta:**
- **📐 Lógica/Figuras**: Patrones, secuencias, formas geométricas
- **📚 Técnica/Conocimiento**: Matemática, ciencia, tecnología
- **👔 Liderazgo/Personalidad**: Enfoque en Transformación Digital

### 🎨 **Interfaz optimizada:**
- **Respuestas gigantes** en rojo para ver rápidamente
- **Sin scroll** - botón fijo en header
- **Responsive** para tablets y móviles
- **Auto-refresh** cada 5 segundos

### 🚀 **Ventajas vs. hotkeys:**
- ✅ **Sin permisos de administrador**
- ✅ **Compatible con cualquier versión de Windows**
- ✅ **Más discreto** durante exámenes
- ✅ **Funciona desde cualquier dispositivo**

## 📞 **Soporte**
Si tienes problemas, verifica:
1. ✅ Python 3.7+ instalado
2. ✅ Entorno virtual activado (`(venv)` aparece en terminal)
3. ✅ Todas las dependencias instaladas
4. ✅ PC y tablet en la misma red WiFi

## 🎯 **Tips para exámenes**
- Mantén la tablet como si tomaras notas
- Usa WiFi estable
- Prueba antes del examen real
- Ten respaldo de internet móvil

¡Perfecto para entrevistas de **Líder de Transformación Digital**! 🚀