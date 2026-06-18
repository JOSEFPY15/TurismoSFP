# San Felipe del Progreso - Sitio Turístico

Página web informativa sobre los atractivos turísticos de San Felipe del Progreso.

## Funcionalidades

- **Galería de sitios turísticos** con filtros por categoría
- **Mapa interactivo** con ubicación de los lugares
- **Formulario de contacto** con envío de correos
- **Aviso de privacidad** para protección de datos
- **Diseño responsivo** optimizado para dispositivos móviles

## Configuración del Envío de Correos

### Requisitos Previos

- Python 3.7+
- pip (gestor de paquetes de Python)

### Instalación

1. **Instalar dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configurar variables de entorno:**
   - Copia el archivo `.env.example` a `.env`:
     ```bash
     cp .env.example .env
     ```
   - Abre `.env` y rellena los valores:
     - `SENDER_EMAIL`: Tu correo de Gmail
     - `SENDER_PASSWORD`: Tu contraseña de aplicación de Gmail
     - `SMTP_SERVER`: smtp.gmail.com (por defecto)
     - `SMTP_PORT`: 587 (por defecto)

### Cómo obtener la Contraseña de Aplicación de Gmail

1. Ve a https://myaccount.google.com/
2. Selecciona "Seguridad" en el menú izquierdo
3. Asegúrate de que la **Verificación en dos pasos** esté habilitada
4. En "Contraseñas de aplicación", selecciona:
   - Aplicación: Correo
   - Dispositivo: Windows, Mac o Linux
5. Copia la contraseña generada de 16 caracteres
6. Pégala en el archivo `.env` en la variable `SENDER_PASSWORD`

### Ejecutar el Servidor

```bash
python app.py
```

El servidor estará disponible en `http://localhost:5000`

## Estructura del Proyecto

```
san-felipe-web/
├── index.html          # Página principal
├── styles.css          # Estilos CSS
├── script.js           # JavaScript para interactividad
├── app.py              # Servidor Flask con envío de correos
├── requirements.txt    # Dependencias de Python
├── .env.example        # Plantilla de configuración
├── .env                # Configuración (NO incluir en repositorio)
└── assets/             # Imágenes y recursos
```

## Cambios Realizados

### Formulario de Contacto
- ✅ Campos: Nombre, Correo electrónico, Mensaje
- ✅ Envío por correo a: katixsanchez1@gmail.com
- ✅ Asunto: "Nuevo mensaje desde el formulario del sitio web"
- ✅ Validación de campos obligatorios
- ✅ Validación de formato de correo
- ✅ Alertas de éxito/error al usuario

### Aviso de Privacidad
- ✅ Agregado en la sección de créditos
- ✅ Texto completo y correctamente formateado
- ✅ Información sobre uso de datos y protección de privacidad

### Servidor Backend (Python/Flask)
- ✅ Envío de correos con SMTP
- ✅ Validación del lado del servidor
- ✅ Manejo de errores robusto
- ✅ Comentarios claros en el código

## Notas de Seguridad

- ⚠️ **NUNCA** compartas tu archivo `.env` en repositorios públicos
- ⚠️ Agrega `.env` a tu `.gitignore`
- ⚠️ La contraseña de aplicación de Gmail es solo para esta aplicación
- ⚠️ Puedes revocar el acceso en cualquier momento desde tu cuenta de Gmail

## Soporte

Para problemas con la configuración de Gmail, consulta:
- https://support.google.com/accounts/answer/185833

---

**Proyecto escolar sobre sitios turísticos de San Felipe del Progreso**
