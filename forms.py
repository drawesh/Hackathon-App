from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed
from wtforms import StringField, PasswordField, SubmitField, TextAreaField, SelectField, DateField, BooleanField, HiddenField
from wtforms.validators import DataRequired, Email, EqualTo, Length, Optional, URL
from email_validator import validate_email, EmailNotValidError

class RegistrationForm(FlaskForm):
    full_name = StringField('Full Name', validators=[DataRequired(), Length(min=2, max=100)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField('Confirm Password', validators=[DataRequired(), EqualTo('password')])
    dob = DateField('Date of Birth', validators=[Optional()])
    section = SelectField('Section', choices=[
        ('', 'Select Section'),
        ('cse', 'Computer Science Engineering'),
        ('ece', 'Electronics and Communication Engineering'),
        ('eee', 'Electrical and Electronics Engineering'),
        ('mech', 'Mechanical Engineering'),
        ('civil', 'Civil Engineering'),
        ('it', 'Information Technology'),
        ('other', 'Other')
    ], validators=[Optional()])
    submit = SubmitField('Register')

class LoginForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Login')

class ProfileForm(FlaskForm):
    full_name = StringField('Full Name', validators=[DataRequired(), Length(min=2, max=100)])
    dob = DateField('Date of Birth', validators=[Optional()])
    section = SelectField('Section', choices=[
        ('', 'Select Section'),
        ('cse', 'Computer Science Engineering'),
        ('ece', 'Electronics and Communication Engineering'),
        ('eee', 'Electrical and Electronics Engineering'),
        ('mech', 'Mechanical Engineering'),
        ('civil', 'Civil Engineering'),
        ('it', 'Information Technology'),
        ('other', 'Other')
    ], validators=[Optional()])
    new_password = PasswordField('New Password', validators=[Optional(), Length(min=6)])
    confirm_new_password = PasswordField('Confirm New Password', validators=[EqualTo('new_password')])
    current_password = PasswordField('Current Password', validators=[DataRequired()])
    submit = SubmitField('Update Profile')

class CreateTeamForm(FlaskForm):
    participation_type = SelectField('Participation Type', choices=[
        ('', 'Select Type'),
        ('solo', 'Solo'),
        ('team', 'Team')
    ], validators=[DataRequired()])
    team_size = SelectField('Team Size', choices=[
        ('2', '2 Members'),
        ('3', '3 Members'),
        ('4', '4 Members')
    ], validators=[Optional()])
    name = StringField('Team Name', validators=[Optional(), Length(min=2, max=100)])
    member1_email = StringField('Member 1 Email (Captain)', validators=[Optional(), Email()])
    member1_name = StringField('Member 1 Name (Captain)', validators=[Optional(), Length(min=2, max=100)])
    member1_captain = BooleanField('Captain', default=True)
    member2_email = StringField('Member 2 Email', validators=[Optional(), Email()])
    member2_name = StringField('Member 2 Name', validators=[Optional(), Length(min=2, max=100)])
    member2_captain = BooleanField('Captain')
    member3_email = StringField('Member 3 Email', validators=[Optional(), Email()])
    member3_name = StringField('Member 3 Name', validators=[Optional(), Length(min=2, max=100)])
    member3_captain = BooleanField('Captain')
    member4_email = StringField('Member 4 Email', validators=[Optional(), Email()])
    member4_name = StringField('Member 4 Name', validators=[Optional(), Length(min=2, max=100)])
    member4_captain = BooleanField('Captain')
    submit = SubmitField('Create Team')

class SubmitProjectForm(FlaskForm):
    project_title = StringField('Project Title', validators=[DataRequired(), Length(min=2, max=200)])
    domain = StringField('Domain', validators=[DataRequired(), Length(min=2, max=100)])
    abstract = TextAreaField('Abstract', validators=[DataRequired(), Length(min=10, max=1000)])
    blueprint_file = FileField('Blueprint File', validators=[Optional(), FileAllowed(['pdf', 'doc', 'docx'], 'PDF and Word documents only!')])
    code_files = FileField('Code Files', validators=[Optional(), FileAllowed(['zip', 'rar', 'tar.gz'], 'Archive files only!')])
    video_link = StringField('Video Demo Link', validators=[Optional(), URL()])
    submit = SubmitField('Submit Project')

class UpdateTeamForm(FlaskForm):
    name = StringField('Team Name', validators=[DataRequired(), Length(min=2, max=100)])
    project_title = StringField('Project Title', validators=[Optional(), Length(min=2, max=200)])
    domain = StringField('Domain', validators=[Optional(), Length(min=2, max=100)])
    submit = SubmitField('Update Team')

class UpdateProjectForm(FlaskForm):
    project_title = StringField('Project Title', validators=[DataRequired(), Length(min=2, max=200)])
    domain = StringField('Domain', validators=[DataRequired(), Length(min=2, max=100)])
    abstract = TextAreaField('Abstract', validators=[DataRequired(), Length(min=10, max=1000)])
    blueprint_file = FileField('Blueprint File', validators=[Optional(), FileAllowed(['pdf', 'doc', 'docx'], 'PDF and Word documents only!')])
    code_files = FileField('Code Files', validators=[Optional(), FileAllowed(['zip', 'rar', 'tar.gz'], 'Archive files only!')])
    video_link = StringField('Video Demo Link', validators=[Optional(), URL()])
    submit = SubmitField('Update Project')

class NoticeForm(FlaskForm):
    title = StringField('Title', validators=[DataRequired(), Length(min=2, max=200)])
    content = TextAreaField('Content', validators=[DataRequired(), Length(min=10, max=2000)])
    submit = SubmitField('Create Notice')

class SettingsForm(FlaskForm):
    # Add settings fields as needed
    submit = SubmitField('Save Settings')
