import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime

from dotenv import load_dotenv
from flask import Flask, jsonify, request

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASE_DIR, ".env"))

app = Flask(__name__, static_folder='.', static_url_path='')

# Configuración de correo SMTP
# IMPORTANTE: Configura estas variables de entorno o reemplázalas con tus datos
SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
SENDER_EMAIL = os.getenv("SENDER_EMAIL", "tu_correo@gmail.com")
SENDER_PASSWORD = os.getenv("SENDER_PASSWORD", "tu_contraseña_app")
RECIPIENT_EMAIL = "katixsanchez1@gmail.com"  # Destinatario del formulario

SMTP_CREDENTIALS_OK = (
    SENDER_EMAIL != "tu_correo@gmail.com"
    and SENDER_PASSWORD != "tu_contraseña_app"
    and SENDER_EMAIL
    and SENDER_PASSWORD
)

if not SMTP_CREDENTIALS_OK:
    print("ERROR: Las credenciales SMTP no están configuradas. Edita el archivo .env con tu correo y contraseña de aplicación.")


def send_email(nombre, correo, mensaje):
    """
    ENVÍO DE CORREO ELECTRÓNICO
    Envía el mensaje del formulario por correo a katixsanchez1@gmail.com
    utilizando SMTP (protocolo estándar de correo).
    """
    try:
        # Crear mensaje con estructura MIME para incluir texto
        msg = MIMEMultipart()
        msg["From"] = SENDER_EMAIL
        msg["To"] = RECIPIENT_EMAIL
        msg["Subject"] = "Nuevo mensaje desde el formulario del sitio web"
        
        # Formato del cuerpo del correo con los datos del formulario
        body = f"""Nombre: {nombre}
Correo: {correo}
Mensaje:
{mensaje}"""
        
        msg.attach(MIMEText(body, "plain"))
        
        # Conectar al servidor SMTP y enviar
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.send_message(msg)
        server.quit()
        
        return True, ""
    except Exception as e:
        error_message = str(e)
        print(f"Error al enviar correo: {error_message}")
        return False, error_message


@app.route("/")
def home():
    return app.send_static_file("index.html")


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

        # Validación de campos obligatorios
        if not nombre or not correo or not mensaje:
            return jsonify(success=False, message="Todos los campos son obligatorios."), 400
        
        # Validación básica del formato de correo
        if "@" not in correo:
            return jsonify(success=False, message="El correo no es válido."), 400

        # ENVÍO DEL CORREO ELECTRÓNICO
        if not SMTP_CREDENTIALS_OK:
            print("Error SMTP: credenciales no configuradas.")
            return jsonify(success=False, message="Ocurrió un error al enviar el mensaje. Credenciales SMTP no configuradas."), 500

        success, error_message = send_email(nombre, correo, mensaje)
        if success:
            return jsonify(success=True, message="Tu mensaje ha sido enviado correctamente."), 200
        else:
            print(f"Error SMTP detectado: {error_message}")
            return jsonify(success=False, message=f"Ocurrió un error al enviar el mensaje. {error_message}"), 500

    except Exception as e:
        print(f"Error en el servidor: {e}")
        return jsonify(success=False, message="Ocurrió un error al enviar el mensaje. Inténtalo nuevamente."), 500


if __name__ == "__main__":
    app.run(debug=True)
