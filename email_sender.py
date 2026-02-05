import smtplib
import os
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from dotenv import load_dotenv

load_dotenv()

def enviar_correo(destinatario, nombre, html):

    msg = MIMEMultipart("alternative")
    msg["Subject"] = "🎂 Feliz Cumpleaños"
    msg["From"] = os.getenv("EMAIL_USER")
    msg["To"] = destinatario

    msg.attach(MIMEText(html, "html"))

    try:
        with smtplib.SMTP(os.getenv("SMTP_SERVER"), int(os.getenv("SMTP_PORT"))) as server:
            server.starttls()
            server.login(os.getenv("EMAIL_USER"), os.getenv("EMAIL_PASS"))
            server.send_message(msg)

        print(f"Correo enviado a {destinatario}")

    except Exception as e:
        print(f"Error enviando correo: {e}")