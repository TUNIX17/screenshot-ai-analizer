# 🚀 Solución para capturas en negro en Chrome

## El problema
Chrome a veces produce capturas de pantalla negras debido a la aceleración por hardware y políticas de seguridad.

## ✅ Soluciones (en orden de efectividad)

### 1. Deshabilitar aceleración por hardware en Chrome
1. Abre Chrome
2. Ve a `chrome://settings/system`  
3. Desactiva **"Usar aceleración por hardware cuando esté disponible"**
4. Reinicia Chrome

### 2. Usar modo incógnito
- Presiona `Ctrl+Shift+N` para abrir ventana incógnito
- Las extensiones no interfieren en este modo

### 3. Cambiar navegador temporalmente
**Navegadores que funcionan mejor:**
- Firefox: `sudo snap install firefox`
- Edge: `sudo snap install code`
- Chromium sin snap: `sudo apt install chromium-browser`

### 4. Deshabilitar extensiones problemáticas
- Ve a `chrome://extensions`
- Deshabilita extensiones de bloqueo de ads o seguridad

### 5. Usar páginas estáticas
- Evita videos, animaciones o contenido DRM
- Prueba con páginas simples primero

## 🔧 ¿Por qué pasa esto?

Chrome usa aceleración por hardware que puede interferir con las capturas de pantalla. La aplicación ya está optimizada para usar PIL ImageGrab que funciona mejor con tu sistema (brillo promedio: 47.4/255).

## 📊 Resultados de tu sistema:
- ✅ PIL ImageGrab: FUNCIONA (851KB, 2560x1440)
- ❌ scrot: Imagen oscura  
- ❌ maim: Imagen oscura
- ❌ gnome-screenshot: No funciona
- ❌ ImageMagick: No funciona

**Recomendación:** Usa PIL ImageGrab (ya configurado como método principal)