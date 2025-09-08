from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

db = SQLAlchemy()

class User(UserMixin, db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    dob = db.Column(db.Date, nullable=True)
    section = db.Column(db.String(50), nullable=True)
    role = db.Column(db.String(20), default='participant')  # participant, admin
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    teams = db.relationship('TeamMember', back_populates='user', cascade='all, delete-orphan')
    projects = db.relationship('Project', back_populates='user', cascade='all, delete-orphan')

    @property
    def password(self):
        raise AttributeError('password is not a readable attribute')

    @password.setter
    def password(self, password):
        self.password_hash = generate_password_hash(password)

    def verify_password(self, password):
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f'<User {self.email}>'

class Team(db.Model):
    __tablename__ = 'teams'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    project_title = db.Column(db.String(200), nullable=True)
    domain = db.Column(db.String(100), nullable=True)
    participation_type = db.Column(db.String(20), nullable=False)  # solo, team
    team_size = db.Column(db.Integer, default=1)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    members = db.relationship('TeamMember', back_populates='team', cascade='all, delete-orphan')
    projects = db.relationship('Project', back_populates='team', cascade='all, delete-orphan')

    @property
    def captain(self):
        return next((member.user for member in self.members if member.is_captain), None)

    def __repr__(self):
        return f'<Team {self.name}>'

class TeamMember(db.Model):
    __tablename__ = 'team_members'

    id = db.Column(db.Integer, primary_key=True)
    team_id = db.Column(db.Integer, db.ForeignKey('teams.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)  # nullable for pending invitations
    email = db.Column(db.String(120), nullable=False)  # for pending invitations
    name = db.Column(db.String(100), nullable=False)  # for pending invitations
    is_captain = db.Column(db.Boolean, default=False)
    status = db.Column(db.String(20), default='pending')  # pending, accepted, rejected
    invited_at = db.Column(db.DateTime, default=datetime.utcnow)
    joined_at = db.Column(db.DateTime, nullable=True)

    # Relationships
    team = db.relationship('Team', back_populates='members')
    user = db.relationship('User', back_populates='teams')

    def __repr__(self):
        return f'<TeamMember {self.email} in Team {self.team_id}>'

class Project(db.Model):
    __tablename__ = 'projects'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    team_id = db.Column(db.Integer, db.ForeignKey('teams.id'), nullable=True)
    project_title = db.Column(db.String(200), nullable=False)
    domain = db.Column(db.String(100), nullable=False)
    abstract = db.Column(db.Text, nullable=False)
    blueprint_file = db.Column(db.String(255), nullable=True)
    code_files = db.Column(db.String(255), nullable=True)
    video_link = db.Column(db.String(500), nullable=True)
    submitted_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    user = db.relationship('User', back_populates='projects')
    team = db.relationship('Team', back_populates='projects')

    def __repr__(self):
        return f'<Project {self.project_title}>'

class Notice(db.Model):
    __tablename__ = 'notices'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    created_by = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    is_active = db.Column(db.Boolean, default=True)

    # Relationships
    creator = db.relationship('User')

    def __repr__(self):
        return f'<Notice {self.title}>'
