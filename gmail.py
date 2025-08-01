import smtplib
import os
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email.header import Header
from email import encoders


















# === CONFIGURA TUS DATOS ===
gmail_user = 'tu@gmail.com'
gmail_password = '1111 2222 3333 4444' 
destinatario = 'destino@gmail.com'





asunto = 'Correo desde Python'
mensaje_cuerpo = 'Hola,\n\nEste correo puede o no contener un archivo adjunto.\nSaludos desde Python 👋'
archivo_adjunto = 'ruta/del/archivo.pdf'  # Cambia esto por tu archivo



# === CREAR EL MENSAJE ===
mensaje = MIMEMultipart()
mensaje['From'] = gmail_user
mensaje['To'] = destinatario
mensaje['Subject'] = Header(asunto, 'utf-8')

# Adjuntar el cuerpo del mensaje como texto plano codificado en UTF-8
mensaje.attach(MIMEText(mensaje_cuerpo, 'plain', 'utf-8'))

# === VERIFICAR SI EL ARCHIVO EXISTE ===
if os.path.isfile(archivo_adjunto):
    try:
        with open(archivo_adjunto, 'rb') as adjunto:
            parte = MIMEBase('application', 'octet-stream')
            parte.set_payload(adjunto.read())
            encoders.encode_base64(parte)

            filename = os.path.basename(archivo_adjunto)
            parte.add_header('Content-Disposition', 'attachment', filename=str(Header(filename, 'utf-8')))
            mensaje.attach(parte)
        print("📎 Archivo adjunto incluido:", filename)
    except Exception as e:
        print("⚠️ Error al leer el archivo, se enviará sin adjunto:", e)
else:
    print("⚠️ El archivo no existe. Se enviará el correo sin adjunto.")



# === ENVIAR EL CORREO ===
try:
    servidor = smtplib.SMTP('smtp.gmail.com', 587)
    servidor.starttls()
    servidor.login(gmail_user, gmail_password)
    servidor.sendmail(gmail_user, destinatario, mensaje.as_string())
    servidor.quit()
    print("✅ Correo enviado correctamente")
except Exception as e:
    print("❌ Error al enviar el correo:", e)
