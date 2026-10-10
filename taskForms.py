from flask_wtf import FlaskForm
from wtforms import BooleanField, StringField, DateTimeField, SelectField, SubmitField
from wtforms.validators import DataRequired

class TaskForm(FlaskForm):
    title = StringField('Title', [DataRequired()])
    description = StringField('Description', [DataRequired()])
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
