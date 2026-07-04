# forms.py
# =====================================================================
# B.Tech Cyber Security Final Year Project: Flask WTForms Schema
# Save Location: /forms.py
# =====================================================================

from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField, SelectField
from wtforms.validators import DataRequired, Email, Length, EqualTo, Regexp

class RegistrationForm(FlaskForm):
    """
    Form definition schema for Student Signups.
    Enforces validation checks, formats constraints, and sanitizes input vectors.
    """
    full_name = StringField('Full Name', validators=[
        DataRequired(message="Full Name is required."),
        Length(min=3, max=100, message="Name must be between 3 and 100 characters.")
    ])
    
    username = StringField('Username', validators=[
        DataRequired(message="Username is required."),
        Length(min=4, max=50, message="Username must be between 4 and 50 characters."),
        Regexp(r'^[\w_]+$', message="Username must contain only letters, numbers, or underscores.")
    ])
    
    email = StringField('Email Address', validators=[
        DataRequired(message="Email address is required."),
        Email(message="Provide a valid, active email address structure.")
    ])
    
    phone_number = StringField('Phone Number', validators=[
        DataRequired(message="Phone number is required."),
        Regexp(r'^\+?[\d\s-]{10,15}$', message="Enter a valid phone number (10 to 15 digits).")
    ])
    
    college_name = StringField('College / University Name', validators=[
        DataRequired(message="College name is required.")
    ])
    
    department = SelectField('Department / Engineering Branch', choices=[
        ('CSE', 'Computer Science & Engineering'),
        ('CS_IS', 'Cyber Security & Information Security'),
        ('IT', 'Information Technology'),
        ('ECE', 'Electronics & Comm Engineering'),
        ('Other', 'Other Allied Branches')
    ], validators=[DataRequired()])
    
    year_of_study = SelectField('Year of Study', choices=[
        ('1', '1st Year'),
        ('2', '2nd Year'),
        ('3', '3rd Year'),
        ('4', '4th Year (Final Year)')
    ], validators=[DataRequired()])
    
    password = PasswordField('Create Password', validators=[
        DataRequired(message="Password is required."),
        Length(min=8, message="Password must have at least 8 characters.")
    ])
    
    confirm_password = PasswordField('Confirm Password', validators=[
        DataRequired(message="Please confirm your chosen password."),
        EqualTo('password', message="Password parameters must match perfectly.")
    ])
    
    terms_accepted = BooleanField('I accept the Terms & Conditions of CyberCore Platform', validators=[
        DataRequired(message="You must accept terms & conditions to construct accounts.")
    ])
    
    submit = SubmitField('Initialize Secured Core Account')


class LoginForm(FlaskForm):
    """
    Form definition for system user logins.
    """
    username_or_email = StringField('Username or Email', validators=[
        DataRequired(message="Enter your registered username or email.")
    ])
    
    password = PasswordField('Account Password', validators=[
        DataRequired(message="Enter your secure account password.")
    ])
    
    remember_me = BooleanField('Remember Session')
    submit = SubmitField('Decrypt Terminal Access')


class ForgotPasswordForm(FlaskForm):
    """
    Form definition for triggering forgot password reset tokens.
    """
    email = StringField('Email Address', validators=[
        DataRequired(message="Registered email address is required."),
        Email(message="Provide a valid email format.")
    ])
    submit = SubmitField('Dispatch Reset Signature')


class ResetPasswordForm(FlaskForm):
    """
    Form definition to change password after resetting through link.
    """
    password = PasswordField('New Password', validators=[
        DataRequired(),
        Length(min=8, message="Password must have at least 8 characters.")
    ])
    confirm_password = PasswordField('Confirm New Password', validators=[
        DataRequired(),
        EqualTo('password', message="Password parameters must match perfectly.")
    ])
    submit = SubmitField('Update Password Signature')


class ChangePasswordForm(FlaskForm):
    """
    Form definition to change password within user settings dashboard.
    """
    current_password = PasswordField('Current Secure Password', validators=[DataRequired()])
    new_password = PasswordField('New Target Password', validators=[
        DataRequired(),
        Length(min=8, message="Password must have at least 8 characters.")
    ])
    confirm_new_password = PasswordField('Confirm New Target Password', validators=[
        DataRequired(),
        EqualTo('new_password', message="Password parameters must match perfectly.")
    ])
    submit = SubmitField('Modify Core Passphrase')
