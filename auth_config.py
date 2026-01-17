# auth_config.py

ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin123"

def check_credentials(username, password):
    return username == ADMIN_USERNAME and password == ADMIN_PASSWORD
