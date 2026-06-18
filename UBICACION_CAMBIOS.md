# 📍 Ubicación Exacta de los Cambios

## 1. Formulario de Contacto - `index.html`

**Ubicación**: Líneas 236-255 (aproximadamente)
**Estado**: ✅ Mantiene los 3 campos requeridos (Nombre, Correo, Mensaje)

```html
<!-- ANTES: El formulario ya existía, sin cambios -->
<!-- DESPUÉS: El formulario sigue igual, pero ahora se maneja por JavaScript -->

<section class="section form-section" id="contacto">
  <div class="section-heading">
    <p class="eyebrow">Contacto</p>
    <h2>Formulario de interes</h2>
  </div>
  <div class="form-panel">
    <form id="contact-form">
      <div class="form-field">
        <label for="nombre">Nombre</label>
        <input id="nombre" name="nombre" type="text" required>
      </div>
      <div class="form-field">
        <label for="correo">Correo</label>
        <input id="correo" name="correo" type="email" required>
      </div>
      <div class="form-field">
        <label for="mensaje">Mensaje</label>
        <textarea id="mensaje" name="mensaje" rows="5" required></textarea>
      </div>
      <button type="submit">Enviar</button>
    </form>
  </div>
</section>
```

---

## 2. Aviso de Privacidad - `index.html` (FOOTER)

**Ubicación**: Líneas 264-271 (en el footer)
**Status**: ✅ REEMPLAZADO CON TEXTO EXACTO SOLICITADO

### ANTES (Incorrecto):
```html
<footer class="footer" id="creditos">
  <p>Aviso de privavidad</p>
  <p>Este sitio web tiene fines exclusivamente eduvatidos e imformativos...</p>
  <!-- Más contenido... -->
</footer>
```

### DESPUÉS (Correcto):
```html
<footer class="footer" id="creditos">
  <!-- SECCIÓN DE AVISO DE PRIVACIDAD -->
  <section class="privacy-section">
    <h3>Aviso de privacidad</h3>
    <p>
      Este sitio web tiene fines educativos e informativos. La información 
      presentada forma parte de un proyecto escolar y tiene como objetivo difundir 
      y dar a conocer los atractivos turísticos de San Felipe del Progreso. Los datos 
      proporcionados a través del formulario de contacto serán utilizados únicamente 
      para atender comentarios o dudas relacionadas con este proyecto y no serán 
      compartidos con terceros.
    </p>
  </section>

  <p class="eyebrow">CREDITOS AL CREADOR</p>
  <h2>creditos</h2>
  <!-- Créditos preservados... -->
</footer>
```

---

## 3. Validación del Formulario - `script.js`

**Ubicación**: Líneas 52-115
**Status**: ✅ CÓDIGO NUEVO AGREGADO

```javascript
// ========================================
// VALIDACIÓN Y ENVÍO DEL FORMULARIO DE CONTACTO
// ========================================
const contactForm = document.getElementById("contact-form");

if (contactForm) {
  contactForm.addEventListener("submit", async (e) => {
    e.preventDefault();

    // Obtener valores del formulario y validar
    const nombre = document.getElementById("nombre").value.trim();
    const correo = document.getElementById("correo").value.trim();
    const mensaje = document.getElementById("mensaje").value.trim();

    // Validación básica del cliente
    if (!nombre || !correo || !mensaje) {
      alert("Por favor, completa todos los campos del formulario.");
      return;
    }

    // Validación del formato de correo electrónico
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (!emailRegex.test(correo)) {
      alert("Por favor, ingresa un correo electrónico válido.");
      return;
    }

    // Envío del formulario al servidor
    try {
      const response = await fetch("/submit", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          nombre: nombre,
          correo: correo,
          mensaje: mensaje,
        }),
      });

      const result = await response.json();

      if (response.ok && result.success) {
        // Mensaje de éxito
        alert("Tu mensaje ha sido enviado correctamente.");
        // Limpiar el formulario
        contactForm.reset();
      } else {
        // Mensaje de error
        alert("Ocurrió un error al enviar el mensaje. Inténtalo nuevamente.");
      }
    } catch (error) {
      console.error("Error al enviar el formulario:", error);
      alert("Ocurrió un error al enviar el mensaje. Inténtalo nuevamente.");
    }
  });
}
```

---

## 4. Servidor Backend - `app.py`

**Status**: ✅ COMPLETAMENTE REESCRITO (de Excel a SMTP)

### CAMBIOS PRINCIPALES:

#### ❌ ELIMINADO:
```python
# Importes antiguos
from openpyxl import Workbook, load_workbook
EXCEL_PATH = os.path.join(BASE_DIR, "mensajes.xlsx")
def ensure_workbook(): ...
```

#### ✅ AGREGADO:
```python
# Nuevos importes para SMTP
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Configuración de SMTP
SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
SENDER_EMAIL = os.getenv("SENDER_EMAIL", "tu_correo@gmail.com")
SENDER_PASSWORD = os.getenv("SENDER_PASSWORD", "tu_contraseña_app")
RECIPIENT_EMAIL = "katixsanchez1@gmail.com"
```

### Función de Envío de Correos (NUEVA):

**Ubicación**: Líneas 24-52
```python
def send_email(nombre, correo, mensaje):
    """
    ENVÍO DE CORREO ELECTRÓNICO
    Envía el mensaje del formulario por correo a katixsanchez1@gmail.com
    utilizando SMTP (protocolo estándar de correo).
    """
    try:
        msg = MIMEMultipart()
        msg["From"] = SENDER_EMAIL
        msg["To"] = RECIPIENT_EMAIL
        msg["Subject"] = "Nuevo mensaje desde el formulario del sitio web"
        
        # FORMATO DEL CUERPO (EXACTO COMO SE SOLICITÓ)
        body = f"""Nombre: {nombre}
Correo: {correo}
Mensaje:
{mensaje}"""
        
        msg.attach(MIMEText(body, "plain"))
        
        # CONECTAR Y ENVIAR
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.send_message(msg)
        server.quit()
        
        return True
    except Exception as e:
        print(f"Error al enviar correo: {e}")
        return False
```

### Función del Endpoint `/submit` (MODIFICADA):

**Ubicación**: Líneas 62-87
```python
@app.route("/submit", methods=["POST"])
def submit_message():
    """
    VALIDACIÓN DEL FORMULARIO
    Valida que todos los campos requeridos estén presentes y no vacíos.
    Luego envía el correo electrónico.
    """
    try:
        data = request.get_json(force=True)
        nombre = data.get("nombre", "").strip()
        correo = data.get("correo", "").strip()
        mensaje = data.get("mensaje", "").strip()

        # VALIDACIÓN DE CAMPOS OBLIGATORIOS
        if not nombre or not correo or not mensaje:
            return jsonify(success=False, message="Todos los campos son obligatorios."), 400
        
        # VALIDACIÓN DE CORREO
        if "@" not in correo:
            return jsonify(success=False, message="El correo no es válido."), 400

        # ENVÍO DEL CORREO ELECTRÓNICO
        if send_email(nombre, correo, mensaje):
            return jsonify(success=True, message="Tu mensaje ha sido enviado correctamente."), 200
        else:
            return jsonify(success=False, message="Ocurrió un error al enviar el mensaje. Inténtalo nuevamente."), 500

    except Exception as e:
        print(f"Error en el servidor: {e}")
        return jsonify(success=False, message="Ocurrió un error al enviar el mensaje. Inténtalo nuevamente."), 500
```

---

## 5. Dependencias - `requirements.txt`

**Status**: ✅ ACTUALIZADO

### ANTES:
```
Flask==3.0.0
openpyxl==3.1.2
```

### DESPUÉS:
```
Flask==3.0.0
python-dotenv==1.0.0
```

**Nota**: `smtplib` viene incluido en Python, no requiere instalación

---

## 6. Nuevos Archivos Creados

✅ `.env.example` - Plantilla de configuración
✅ `.env` - Variables de entorno (crear copiando .env.example)
✅ `.gitignore` - Protección de datos sensibles
✅ `README.md` - Guía de configuración
✅ `CAMBIOS.md` - Resumen de cambios
✅ `PRUEBAS.md` - Guía de pruebas

---

## 📊 Resumen de Cambios por Archivo

| Archivo | Cambio | Líneas |
|---------|--------|--------|
| `app.py` | Reescrito (Excel → SMTP) | 1-96 |
| `script.js` | Agregado validación y envío | 52-115 |
| `index.html` | Actualizado aviso de privacidad | 264-271 |
| `requirements.txt` | Actualizado dependencias | 1-2 |
| `.env.example` | CREADO | Nuevo |
| `.gitignore` | CREADO | Nuevo |
| `README.md` | CREADO | Nuevo |

---

## 🔍 Verificación de Comentarios en el Código

✅ **En `app.py`:**
- Línea 25: "ENVÍO DE CORREO ELECTRÓNICO"
- Línea 63: "VALIDACIÓN DEL FORMULARIO"
- Línea 69: "VALIDACIÓN DE CAMPOS OBLIGATORIOS"
- Línea 74: "VALIDACIÓN DE CORREO"
- Línea 77: "ENVÍO DEL CORREO ELECTRÓNICO"

✅ **En `script.js`:**
- Línea 50: "VALIDACIÓN Y ENVÍO DEL FORMULARIO DE CONTACTO"
- Línea 58: "Obtener valores del formulario y validar"
- Línea 62: "Validación básica del cliente"
- Línea 68: "Validación del formato de correo electrónico"
- Línea 75: "Envío del formulario al servidor"
- Línea 94: "Mensaje de éxito"
- Línea 99: "Mensaje de error"

✅ **En `index.html`:**
- Línea 265: "SECCIÓN DE AVISO DE PRIVACIDAD"

---

## 🎯 Funcionalidades Preservadas

✅ Menú de navegación
✅ Galería de sitios turísticos
✅ Filtros por categoría
✅ Mapa interactivo
✅ Video
✅ Tabla de sitios
✅ Diseño original
✅ Colores originales
✅ Tipografías originales
✅ Distribución de elementos
✅ Créditos intactos

---

## ⚙️ Configuración Necesaria

Antes de ejecutar, DEBES:
1. Copiar `.env.example` a `.env`
2. Configurar SENDER_EMAIL y SENDER_PASSWORD con tus datos de Gmail
3. Ejecutar `pip install -r requirements.txt`
4. Ejecutar `python app.py`

Ver [README.md](README.md) para instrucciones detalladas.
