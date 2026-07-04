# utils.py
# =====================================================================
# B.Tech Cyber Security Final Year Project: Authentication Helpers & Validators
# Save Location: /utils.py
# =====================================================================

import re
from flask import request

def validate_password_strength(password: str) -> tuple[bool, str]:
    """
    Enforces OWASP standard secure passwords structure:
    - Minimum length of 8 characters
    - Must contain at least one uppercase letter (A-Z)
    - Must contain at least one lowercase letter (a-z)
    - Must contain at least one number (0-9)
    - Must contain at least one special character (e.g. !@#$%^&*()_+-=[]{}|;':",./<>?)
    """
    if len(password) < 8:
        return False, "Password length must be at least 8 characters."
        
    if not re.search(r'[A-Z]', password):
        return False, "Password must contain at least one uppercase letter (A-Z)."
        
    if not re.search(r'[a-z]', password):
        return False, "Password must contain at least one lowercase letter (a-z)."
        
    if not re.search(r'\d', password):
        return False, "Password must contain at least one numeric digit (0-9)."
        
    if not re.search(r'[!@#$%^&*()_+=\-\[\]{}|;:\'",\./<>?]', password):
        return False, "Password must contain at least one special character (e.g., @, #, $, %, etc.)."
        
    return True, "Strong passphrase complexity verified successfully."

def get_client_ip() -> str:
    """
    Safely retrieves the caller client IP address.
    Handles proxy headers (X-Forwarded-For) in cloud container ingress paths.
    """
    if request.headers.get('X-Forwarded-For'):
        # Split proxy chain and get the actual originator IP
        ip = request.headers.get('X-Forwarded-For').split(',')[0].strip()
    else:
        ip = request.remote_addr or "127.0.0.1"
    return ip
