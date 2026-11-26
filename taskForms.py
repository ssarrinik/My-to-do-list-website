from flask_wtf import FlaskForm
from wtforms import BooleanField, StringField, DateTimeField, SelectField, SubmitField, TextAreaField,  TimeField
from wtforms.fields.simple import PasswordField, EmailField
from wtforms.validators import DataRequired, Email, Length, EqualTo


class TaskForm(FlaskForm):
    title = StringField('Title', [DataRequired()])
    description = TextAreaField('Description', [DataRequired("30")])
    due_date = DateTimeField('Due Date', format='%Y-%m-%dT%H:%M', validators=[DataRequired("Please enter a valid date")])
    completed = BooleanField("Is it completed?")
    priority = SelectField(
        'Options',
        choices=[
            ('', 'Choose priority...'),
            ('low', 'Low'),
            ('medium', 'Medium'),
            ('high', 'High')
        ],
        validators=[DataRequired(message="Please select a priority.")])
    submit = SubmitField('New Task')
    time = DateTimeField("Duration?", format="%H:%M")


class UpdateTaskForm(FlaskForm):
    title = StringField('Title', [DataRequired()])
    description = TextAreaField('Description', [DataRequired()])
    due_date = DateTimeField('Due Date', format='%Y-%m-%dT%H:%M', validators=[DataRequired("Please enter a valid date")])
    completed = BooleanField("Is it completed?")
    priority = SelectField(
        'Options',
        choices=[
            ('', 'Choose priority...'),
            ('low', 'Low'),
            ('medium', 'Medium'),
            ('high', 'High')
        ],
        validators=[DataRequired(message="Please select a priority.")])
    submit = SubmitField('Update Task')
    delete = SubmitField('Delete')
    time = DateTimeField("For how much time?", format="%H:%M")


class LoginForm(FlaskForm):
    email = EmailField(
        'Email',
        validators=[DataRequired(), Email(message="Enter a valid email address.")],
        render_kw={"placeholder": "you@example.com"}
    )
    password = PasswordField(
        'Password',
        validators=[DataRequired()],
        render_kw={"placeholder": "Enter your password"}
    )
    remember_me = BooleanField('Remember me')
    submit = SubmitField('Log In')


class RegisterForm(FlaskForm):
    username = StringField(
        'Username',
        validators=[
            DataRequired(),
            Length(min=3, max=100, message="Username must be between 3 and 100 characters.")
        ],
        render_kw={"placeholder": "Choose a username"}
    )
    email = EmailField(
        'Email',
        validators=[DataRequired(), Email(message="Enter a valid email address.")],
        render_kw={"placeholder": "you@example.com"}
    )
    password = PasswordField(
        'Password',
        validators=[
            DataRequired(),
            Length(min=8, message="Password must be at least 8 characters long.")
        ],
        render_kw={"placeholder": "Create a password (min. 8 chars)"}
    )
    confirm_password = PasswordField(
        'Confirm Password',
        validators=[
            DataRequired(),
            EqualTo('password', message="Passwords must match.")
        ],
        render_kw={"placeholder": "Repeat your password"}
    )
    submit = SubmitField('Create Account')
