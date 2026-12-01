from dotenv import load_dotenv
import os

load_dotenv()

#path
PATH_SALVAR = os.getenv('PATH_SALVAR')

#banco
DB_USER = os.getenv('DB_USER')
DB_PASSWORD = os.getenv('DB_PASSWORD')
DB = os.getenv('DB')

#smtp
SMTP_USER = os.getenv('SMTP_USER')
SMTP_PASSWORD = os.getenv('SMTP_PASSWORD')