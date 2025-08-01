import smtplib
import os
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email.header import Header
from email.utils import formataddr, formatdate
from email import encoders

# === DATOS DE CONFIGURACIÓN (AJUSTA ESTO) ===
correo_hosting = 'info@tudominio.com'
contraseña = 'tu_contraseña'
servidor_smtp = 'mail.tudominio.com'  # o smtp.tudominio.com
puerto_smtp = 587  # o 465 si usas SSL

destinatario = 'destino@ejemplo.com'
asunto = 'Correo desde mi hosting con Python'
mensaje_cuerpo = 'Este es un correo enviado desde un servidor SMTP personalizado del hosting.'
archivo_adjunto = 'documento.pdf'  # Opcional

# === CREAR EL MENSAJE ===
mensaje = MIMEMultipart()
mensaje['From'] = formataddr((str(Header("Remitente Hosting", 'utf-8')), correo_hosting))
mensaje['To'] = destinatario
mensaje['Subject'] = Header(asunto, 'utf-8')
mensaje['Date'] = formatdate(localtime=True)

mensaje.attach(MIMEText(mensaje_cuerpo, 'plain', 'utf-8'))

# === ADJUNTAR ARCHIVO SI EXISTE ===
if os.path.isfile(archivo_adjunto):
    try:
        with open(archivo_adjunto, 'rb') as f:
            parte = MIMEBase('application', 'octet-stream')
            parte.set_payload(f.read())
            encoders.encode_base64(parte)
            filename = os.path.basename(archivo_adjunto)
            parte.add_header('Content-Disposition', 'attachment', filename=('utf-8', '', filename))
            mensaje.attach(parte)
        print(f"📎 Archivo adjunto incluido: {filename}")
    except Exception as e:
        print(f"⚠️ Error al adjuntar archivo: {e}")
else:
    print("⚠️ Archivo no encontrado. Se enviará sin adjunto.")

# === ENVIAR EL CORREO ===
try:
    servidor = smtplib.SMTP(servidor_smtp, puerto_smtp)
    servidor.ehlo()
    servidor.starttls()
    servidor.login(correo_hosting, contraseña)
    servidor.sendmail(correo_hosting, destinatario, mensaje.as_string())
    servidor.quit()
    print("✅ Correo enviado correctamente desde el hosting")
except Exception as e:
    print("❌ Error al enviar el correo:", e)
