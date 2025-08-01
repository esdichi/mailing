from mailjet_rest import Client

API_KEY = ''
API_SECRET = ''

mailjet = Client(auth=(API_KEY, API_SECRET), version='v3.1')

data = {
  'Messages': [
    {
      "From": {
        "Email": "tucorre@gmail.com",
        "Name": "Nombre"
      },
      "To": [
        {
          "Email": "tucorreo@gmail.com",
          "Name": "Nombre"
        }
      ],
      "Subject": "Correo desde Mailjet y Python",
      "TextPart": "Hola, este correo se envió usando Mailjet y Python.",
      "HTMLPart": "<h3>Hola, este correo se envió usando Mailjet y Python.</h3>"
    }
  ]
}

result = mailjet.send.create(data=data)

if result.status_code == 200:
    print("✅ Correo enviado con éxito")
else:
    print(f"❌ Error: {result.status_code} - {result.json()}")