import smtplib
from ..utils.config import (SMTP_USER, SMTP_PASSWORD)

def email_send(html_message):
    try:
        with smtplib.SMTP('smtp.office365.com', 587, timeout=30) as smtp:
               smtp.starttls()
               smtp.login(SMTP_USER, SMTP_PASSWORD)
               smtp.send_message(html_message)

        print('[FIM] Email enviado com sucesso')
    except Exception as e:
         raise('[ERRO] Erro tentando enviar o email.') from e
            
