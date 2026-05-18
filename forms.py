from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, InputRequired, Email, Length

class RegisterForm(FlaskForm):
    # Enforces 50-char max, sets default school domain, and provides layout helper context
    email = StringField(
        'Email', 
        validators=[
            InputRequired(), 
            Email(), 
            Length(max=50)
        ], 
        description="Your school email address", 
        default="student@tup.edu.ph"
    )
    password = PasswordField(
        'Password', 
        validators=[
            DataRequired(), 
            Length(min=6, message="Password must be at least 6 characters.")
        ]
    )
    submit = SubmitField('Sign Up')

class LoginForm(FlaskForm):
    # Standardizes matching input length restrictions for handling login validations
    email = StringField(
        'Email', 
        validators=[
            InputRequired(), 
            Email(), 
            Length(max=50)
        ]
    )
    password = PasswordField(
        'Password', 
        validators=[
            DataRequired()
        ]
    )
    submit = SubmitField('Login')