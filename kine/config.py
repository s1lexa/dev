# ============================================
# 📄 config.py
# ============================================
import os


class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'

    # Informations du centre
    CENTRE_NAME = "Centre de Kinésiologie Granville"
    CENTRE_ADDRESS = "12 Rue du Port, 50400 Granville"
    CENTRE_PHONE = "02 33 XX XX XX"
    CENTRE_EMAIL = "contact@kinesio-granville.fr"

    # Coordonnées GPS pour OpenStreetMap
    CENTRE_LAT = 48.8366
    CENTRE_LON = -1.5972

    # Configuration email (à adapter selon votre serveur SMTP)
    MAIL_SERVER = os.environ.get('MAIL_SERVER', 'smtp.gmail.com')
    MAIL_PORT = int(os.environ.get('MAIL_PORT', 587))
    MAIL_USE_TLS = True
    MAIL_USERNAME = os.environ.get('MAIL_USERNAME')
    MAIL_PASSWORD = os.environ.get('MAIL_PASSWORD')
