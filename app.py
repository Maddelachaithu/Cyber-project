# app.py
# =====================================================================
# B.Tech Cyber Security Final Year Project: Flask Application Entry Point
# Platform: Cyber Security Learning & Attack Simulation Platform
# Save Location: /app.py
# =====================================================================

import os
from flask import Flask, jsonify
from config import Config
from models import db
from database import init_db

def create_app():
    """
    Application Factory pattern to securely compile Flask extensions,
    load parameters from configuration, and bind ORM database connections.
    """
    app = Flask(__name__)
    
    # Load configuration
    app.config.from_object(Config)
    
    # Initialize SQLAlchemy database tables
    init_db(app)

    # Register Blueprints
    from routes.auth import auth_bp
    from routes.dashboard import dashboard_bp
    from routes.labs import labs_bp
    from routes.ctf import ctf_bp
    from routes.admin import admin_bp
    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(labs_bp)
    app.register_blueprint(ctf_bp)
    app.register_blueprint(admin_bp)
    
    # Health check endpoint
    @app.route('/api/health')
    def health_check():
        return jsonify({
            "status": "healthy",
            "database_connection": "active",
            "environment": os.getenv('FLASK_ENV', 'production')
        })
        
    return app

if __name__ == "__main__":
    app = create_app()
    # Bind to host 0.0.0.0 and secure standard port configurations
    app.run(host="0.0.0.0", port=5000, debug=True)
