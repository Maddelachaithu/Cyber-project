# database.py
# =====================================================================
# B.Tech Cyber Security Final Year Project: Database Initialization Utility
# Platform: Cyber Security Learning & Attack Simulation Platform
# Save Location: /database.py
# =====================================================================

import sys
from models import db
from models.role import Role
from models.user import User

def init_db(app):
    """
    Initializes the database schema tables inside the Flask App Context,
    creates tables if they do not exist, and pre-seeds necessary values.
    """
    try:
        # Binds the SQLAlchemy engine and metadata to the current Flask runtime context
        db.init_app(app)
        
        with app.app_context():
            print("[*] Connecting to the cyber security platform database...")
            
            # Create all schemas defined in SQLAlchemy Models package
            db.create_all()
            print("[+] All database tables generated successfully.")
            
            # Pre-seed User Roles if empty
            if Role.query.first() is None:
                print("[*] Pre-seeding system security roles (Student, Instructor, Admin)...")
                student_role = Role(name="Student", description="General student learner role.")
                instructor_role = Role(name="Instructor", description="Educator with course building privileges.")
                admin_role = Role(name="Administrator", description="Super-user audit console.")
                
                db.session.add(student_role)
                db.session.add(instructor_role)
                db.session.add(admin_role)
                db.session.commit()
                print("[+] Security roles injected successfully.")
                
    except Exception as e:
        print(f"[-] CRITICAL ERROR: Database initialization failed: {e}", file=sys.stderr)
        sys.exit(1)
