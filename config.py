# config.py
import os

MYSQL = {
    "user": os.getenv("DB_USER", "root"),
    "password": os.getenv("DB_PASSWORD", "yourpassword"),
    "host": os.getenv("DB_HOST", "localhost"),
    "database": os.getenv("DB_NAME", "scholarship_system"),
    "port": os.getenv("DB_PORT", "3306"),
}

# App settings
SECRET_KEY = os.getenv("SECRET_KEY", "change_this_secret")
