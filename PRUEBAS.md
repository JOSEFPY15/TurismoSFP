# 🧪 Guía de Prueba y Verificación

## Requisitos Previos

Asegúrate de tener instalados:
- Python 3.7 o superior
- pip (gestor de paquetes de Python)

## Paso 1: Configuración Inicial

### 1.1 Instalar dependencias
```bash
pip install -r requirements.txt
```

### 1.2 Configurar variables de entorno
```bash
cp .env.example .env
```

Edita el archivo `.env` y rellena:
```
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SENDER_EMAIL=tu_correo@gmail.com
SENDER_PASSWORD=tu_contraseña_app
```

**Para obtener la contraseña de aplicación de Gmail:**
1. Ve a https://myaccount.google.com/
2. Selecciona "Seguridad"
3. Habilita "Verificación en dos pasos" si no está habilitada
4. En "Contraseñas de aplicación":
   - Aplicación: Correo
   - Dispositivo: Linux, Mac u otro
5. Copia la contraseña de 16 caracteres
6. Pégala en `.env`

## Paso 2: Ejecutar el Servidor

```bash
python app.py
```

Deberías ver:
```
WARNING in app.run()
 * Running on http://127.0.0.1:5000
```

## Paso 3: Pruebas del Navegador

### 3.1 Accede a la página
Abre en tu navegador: **http://localhost:5000**

### 3.2 Verifica el contenido

✅ **Elementos que debes ver:**
- [ ] Encabezado con navegación
- [ ] Galería de sitios turísticos
- [ ] Filtros de categorías funcionando
- [ ] Mapa interactivo
- [ ] Video
- [ ] Tabla de sitios
- [ ] Formulario de contacto con 3 campos (Nombre, Correo, Mensaje)
- [ ] Sección de "Aviso de privacidad" en el footer
- [ ] Créditos intactos

### 3.3 Prueba del formulario

**Prueba 1: Validación de campos vacíos**
1. Haz clic en "Enviar" sin llenar nada
2. Deberías ver: "Por favor, completa todos los campos del formulario."

**Prueba 2: Validación de correo inválido**
1. Llena:
   - Nombre: "Test User"
   - Correo: "correo_invalido"
   - Mensaje: "Test message"
2. Haz clic en "Enviar"
3. Deberías ver: "Por favor, ingresa un correo electrónico válido."

**Prueba 3: Envío exitoso**
1. Llena:
   - Nombre: "Mi Nombre"
   - Correo: "micorreo@ejemplo.com"
   - Mensaje: "Este es un mensaje de prueba"
2. Haz clic en "Enviar"
3. Deberías ver: **"Tu mensaje ha sido enviado correctamente."**

✅ **Verifica tu correo de Gmail:**
- Abre tu bandeja de entrada de katixsanchez1@gmail.com
- Deberías recibir un correo con:
  - **Asunto**: "Nuevo mensaje desde el formulario del sitio web"
  - **Cuerpo**:
    ```
    Nombre: Mi Nombre
    Correo: micorreo@ejemplo.com
    Mensaje:
    Este es un mensaje de prueba
    ```

**Prueba 4: Error de conexión (opcional)**
1. Apaga el servidor o desconéctate de internet
2. Intenta enviar un mensaje
3. Deberías ver: "Ocurrió un error al enviar el mensaje. Inténtalo nuevamente."

## Paso 4: Verificación del Código

### 4.1 Abre el Formulario de Contacto
- [ ] Verifica que hay 3 campos: Nombre, Correo, Mensaje
- [ ] Verifica que todos son campos requeridos

### 4.2 Inspecciona el Aviso de Privacidad
- [ ] Busca "Aviso de privacidad" en el footer
- [ ] Verifica que el texto es exacto y completo
- [ ] Verifica que está en la misma sección que los créditos

### 4.3 Verifica los Comentarios en el Código

**En script.js:**
- [ ] Búsca: "VALIDACIÓN Y ENVÍO DEL FORMULARIO DE CONTACTO"
- [ ] Verifica que hay comentarios sobre validación
- [ ] Verifica que el envío es por AJAX

**En app.py:**
- [ ] Búsca: "ENVÍO DE CORREO ELECTRÓNICO"
- [ ] Búsca: "VALIDACIÓN DEL FORMULARIO"
- [ ] Verifica que usa smtplib y no openpyxl

**En index.html:**
- [ ] Búsca: "SECCIÓN DE AVISO DE PRIVACIDAD"
- [ ] Verifica que el texto es exacto

## Paso 5: Verificación de Funcionalidades Existentes

Asegúrate de que todo lo original sigue funcionando:
- [ ] Menú de navegación
- [ ] Filtros de sitios turísticos
- [ ] Scroll suave
- [ ] Mapa de Google
- [ ] Tabla responsiva
- [ ] Video embebido
- [ ] Estilos y colores originales

## 🚨 Solución de Problemas

### Error: "ModuleNotFoundError: No module named 'flask'"
**Solución**: Ejecuta `pip install -r requirements.txt`

### Error: "ModuleNotFoundError: No module named 'dotenv'"
**Solución**: Ejecuta `pip install python-dotenv`

### Error: "Connection refused" al enviar correo
**Solución**: 
- Verifica que el `.env` esté configurado correctamente
- Verifica que la contraseña de aplicación sea correcta
- Verifica que Gmail tiene habilitada la autenticación de dos factores
- Espera unos minutos si acabas de crear la contraseña

### Error: "550 5.7.1 Authentication failed"
**Solución**:
- La contraseña de aplicación es incorrecta
- Regenera una nueva contraseña en tu cuenta de Gmail

### El correo no llega a katixsanchez1@gmail.com
**Verificar**:
- Revisa la carpeta de spam/correo no deseado
- Verifica que la dirección de Gmail esté correcta
- Revisa el código del servidor (terminal) para ver si hay errores

## ✅ Checklist Final

- [ ] Servidor ejecutándose sin errores
- [ ] Página accesible en http://localhost:5000
- [ ] Formulario visible con 3 campos
- [ ] Validación funcionando
- [ ] Correo recibido en katixsanchez1@gmail.com
- [ ] Formato del correo correcto
- [ ] Alerta de éxito mostrando mensaje correcto
- [ ] Aviso de privacidad visible en el footer
- [ ] Diseño original preservado
- [ ] Código comentado correctamente

---

## 📞 Ayuda Adicional

**Documentos útiles:**
- [README.md](README.md) - Guía de configuración
- [CAMBIOS.md](CAMBIOS.md) - Resumen de cambios realizados
- [Gmail Help](https://support.google.com/accounts/answer/185833) - Ayuda de Gmail

**Si necesitas debugging:**
1. Abre la consola de desarrollador (F12) en el navegador
2. Pestaña "Network" para ver las peticiones
3. Pestaña "Console" para ver los errores de JavaScript
4. Terminal donde corre Python para ver los errores del servidor
