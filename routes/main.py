from flask import Blueprint, render_template, redirect, url_for, flash, request, current_app, send_from_directory
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.utils import secure_filename
from models import db, User, Team, TeamMember, Project, Notice
from forms import (
    RegistrationForm, LoginForm, ProfileForm, CreateTeamForm,
    SubmitProjectForm, UpdateTeamForm, UpdateProjectForm, NoticeForm, SettingsForm
)
from flask_mail import Message
from datetime import datetime
import os

main = Blueprint('main', __name__)

# Helper functions
def save_file(file, folder):
    if file:
        filename = secure_filename(file.filename)
        file_path = os.path.join(current_app.config['UPLOAD_FOLDER'], folder)
        os.makedirs(file_path, exist_ok=True)
        file.save(os.path.join(file_path, filename))
        return filename
    return None

def send_invitation_email(email, name, team_name):
    # This would send an email invitation
    # For now, just return success
    return True

# Routes
@main.route('/')
def index():
    return render_template('index.html')

@main.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))

    form = RegistrationForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user:
            flash('Email already registered', 'danger')
            return redirect(url_for('main.register'))

        user = User(
            full_name=form.full_name.data,
            email=form.email.data,
            dob=form.dob.data,
            section=form.section.data
        )
        user.password = form.password.data

        db.session.add(user)
        db.session.commit()

        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('main.login'))

    return render_template('register.html', form=form)

@main.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))

    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and user.verify_password(form.password.data):
            login_user(user)
            next_page = request.args.get('next')
            return redirect(next_page) if next_page else redirect(url_for('main.dashboard'))
        else:
            flash('Invalid email or password', 'danger')

    return render_template('login.html', form=form)

@main.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('main.index'))

@main.route('/dashboard')
@login_required
def dashboard():
    # Get user's team and project info
    team_member = TeamMember.query.filter_by(user_id=current_user.id, status='accepted').first()
    team = team_member.team if team_member else None
    project = Project.query.filter_by(user_id=current_user.id).first() if not team else Project.query.filter_by(team_id=team.id).first()

    return render_template('dashboard.html', team=team, project=project)

@main.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    form = ProfileForm()
    if form.validate_on_submit():
        if not current_user.verify_password(form.current_password.data):
            flash('Current password is incorrect', 'danger')
            return redirect(url_for('main.profile'))

        current_user.full_name = form.full_name.data
        current_user.dob = form.dob.data
        current_user.section = form.section.data

        if form.new_password.data:
            current_user.password = form.new_password.data

        db.session.commit()
        flash('Profile updated successfully', 'success')
        return redirect(url_for('main.profile'))

    elif request.method == 'GET':
        form.full_name.data = current_user.full_name
        form.dob.data = current_user.dob
        form.section.data = current_user.section

    return render_template('profile.html', form=form)

@main.route('/create_team', methods=['GET', 'POST'])
@login_required
def create_team():
    # Check if user is already in a team
    existing_member = TeamMember.query.filter_by(user_id=current_user.id, status='accepted').first()
    if existing_member:
        flash('You are already part of a team', 'warning')
        return redirect(url_for('main.dashboard'))

    form = CreateTeamForm()
    if form.validate_on_submit():
        # Create team
        team = Team(
            name=form.name.data,
            participation_type=form.participation_type.data,
            team_size=int(form.team_size.data) if form.team_size.data else 1
        )
        db.session.add(team)
        db.session.flush()  # Get team ID

        # Add captain
        captain = TeamMember(
            team_id=team.id,
            user_id=current_user.id,
            email=current_user.email,
            name=current_user.full_name,
            is_captain=True,
            status='accepted',
            joined_at=datetime.utcnow()
        )
        db.session.add(captain)

        # Add other members if team
        if form.participation_type.data == 'team':
            members_data = [
                (form.member2_email.data, form.member2_name.data, form.member2_captain.data),
                (form.member3_email.data, form.member3_name.data, form.member3_captain.data),
                (form.member4_email.data, form.member4_name.data, form.member4_captain.data)
            ]

            for email, name, is_captain in members_data:
                if email and name:
                    member = TeamMember(
                        team_id=team.id,
                        email=email,
                        name=name,
                        is_captain=is_captain,
                        status='pending'
                    )
                    db.session.add(member)
                    # Send invitation email
                    send_invitation_email(email, name, team.name)

        db.session.commit()
        flash('Team created successfully!', 'success')
        return redirect(url_for('main.dashboard'))

    return render_template('create_team.html', form=form)

@main.route('/team_info')
@login_required
def team_info():
    team_member = TeamMember.query.filter_by(user_id=current_user.id, status='accepted').first()
    if not team_member:
        flash('You are not part of any team', 'warning')
        return redirect(url_for('main.dashboard'))

    team = team_member.team
    members = team.members
    is_captain = team_member.is_captain

    return render_template('team_info.html', team=team, members=members, is_captain=is_captain)

@main.route('/update_team_info', methods=['GET', 'POST'])
@login_required
def update_team_info():
    team_member = TeamMember.query.filter_by(user_id=current_user.id, status='accepted').first()
    if not team_member or not team_member.is_captain:
        flash('You are not authorized to update team information', 'danger')
        return redirect(url_for('main.dashboard'))

    team = team_member.team
    form = UpdateTeamForm()

    if form.validate_on_submit():
        team.name = form.name.data
        team.project_title = form.project_title.data
        team.domain = form.domain.data
        db.session.commit()
        flash('Team information updated successfully', 'success')
        return redirect(url_for('main.team_info'))

    elif request.method == 'GET':
        form.name.data = team.name
        form.project_title.data = team.project_title
        form.domain.data = team.domain

    return render_template('update_team_info.html', form=form)

@main.route('/submit_project', methods=['GET', 'POST'])
@login_required
def submit_project():
    # Check if user already has a project
    team_member = TeamMember.query.filter_by(user_id=current_user.id, status='accepted').first()
    if team_member:
        existing_project = Project.query.filter_by(team_id=team_member.team_id).first()
    else:
        existing_project = Project.query.filter_by(user_id=current_user.id).first()

    if existing_project:
        flash('You have already submitted a project', 'warning')
        return redirect(url_for('main.dashboard'))

    form = SubmitProjectForm()
    if form.validate_on_submit():
        blueprint_filename = save_file(form.blueprint_file.data, 'blueprints')
        code_filename = save_file(form.code_files.data, 'code')

        project = Project(
            user_id=current_user.id,
            team_id=team_member.team_id if team_member else None,
            project_title=form.project_title.data,
            domain=form.domain.data,
            abstract=form.abstract.data,
            blueprint_file=blueprint_filename,
            code_files=code_filename,
            video_link=form.video_link.data
        )

        db.session.add(project)
        db.session.commit()
        flash('Project submitted successfully!', 'success')
        return redirect(url_for('main.dashboard'))

    return render_template('submit_project.html', form=form)

@main.route('/project_info')
@login_required
def project_info():
    team_member = TeamMember.query.filter_by(user_id=current_user.id, status='accepted').first()
    if team_member:
        project = Project.query.filter_by(team_id=team_member.team_id).first()
    else:
        project = Project.query.filter_by(user_id=current_user.id).first()

    if not project:
        flash('No project found', 'warning')
        return redirect(url_for('main.dashboard'))

    return render_template('project_info.html', project=project)

@main.route('/update_project_info', methods=['GET', 'POST'])
@login_required
def update_project_info():
    team_member = TeamMember.query.filter_by(user_id=current_user.id, status='accepted').first()
    if team_member:
        project = Project.query.filter_by(team_id=team_member.team_id).first()
        if not team_member.is_captain:
            flash('Only team captain can update project information', 'danger')
            return redirect(url_for('main.dashboard'))
    else:
        project = Project.query.filter_by(user_id=current_user.id).first()

    if not project:
        flash('No project found', 'warning')
        return redirect(url_for('main.dashboard'))

    form = UpdateProjectForm()
    if form.validate_on_submit():
        project.project_title = form.project_title.data
        project.domain = form.domain.data
        project.abstract = form.abstract.data

        if form.blueprint_file.data:
            blueprint_filename = save_file(form.blueprint_file.data, 'blueprints')
            project.blueprint_file = blueprint_filename

        if form.code_files.data:
            code_filename = save_file(form.code_files.data, 'code')
            project.code_files = code_filename

        project.video_link = form.video_link.data
        db.session.commit()
        flash('Project updated successfully', 'success')
        return redirect(url_for('main.project_info'))

    elif request.method == 'GET':
        form.project_title.data = project.project_title
        form.domain.data = project.domain
        form.abstract.data = project.abstract
        form.video_link.data = project.video_link

    return render_template('update_project_info.html', form=form)

@main.route('/notices')
@login_required
def notices():
    notices = Notice.query.filter_by(is_active=True).order_by(Notice.created_at.desc()).all()
    return render_template('notices.html', notices=notices)

@main.route('/settings', methods=['GET', 'POST'])
@login_required
def settings():
    form = SettingsForm()
    if form.validate_on_submit():
        # Handle settings update
        flash('Settings updated successfully', 'success')
        return redirect(url_for('main.settings'))

    return render_template('settings.html', form=form)

@main.route('/send_invitation_email', methods=['POST'])
@login_required
def send_invitation_email_route():
    data = request.get_json()
    email = data.get('email')
    name = data.get('name')

    if not email or not name:
        return {'success': False, 'error': 'Email and name are required'}

    # Check if user is captain
    team_member = TeamMember.query.filter_by(user_id=current_user.id, status='accepted').first()
    if not team_member or not team_member.is_captain:
        return {'success': False, 'error': 'Unauthorized'}

    # Send invitation
    success = send_invitation_email(email, name, team_member.team.name)
    if success:
        return {'success': True}
    else:
        return {'success': False, 'error': 'Failed to send invitation'}

@main.route('/remove_team_member/<int:member_id>', methods=['POST'])
@login_required
def remove_team_member(member_id):
    team_member = TeamMember.query.filter_by(user_id=current_user.id, status='accepted').first()
    if not team_member or not team_member.is_captain:
        flash('Unauthorized', 'danger')
        return redirect(url_for('main.team_info'))

    member_to_remove = TeamMember.query.get_or_404(member_id)
    if member_to_remove.team_id != team_member.team_id:
        flash('Member not found in your team', 'danger')
        return redirect(url_for('main.team_info'))

    db.session.delete(member_to_remove)
    db.session.commit()
    flash('Team member removed successfully', 'success')
    return redirect(url_for('main.team_info'))

@main.route('/delete_team', methods=['POST'])
@login_required
def delete_team():
    team_member = TeamMember.query.filter_by(user_id=current_user.id, status='accepted').first()
    if not team_member or not team_member.is_captain:
        flash('Unauthorized', 'danger')
        return redirect(url_for('main.dashboard'))

    team = team_member.team

    # Delete all team members and projects
    TeamMember.query.filter_by(team_id=team.id).delete()
    Project.query.filter_by(team_id=team.id).delete()
    db.session.delete(team)
    db.session.commit()

    flash('Team deleted successfully', 'success')
    return redirect(url_for('main.dashboard'))

@main.route('/uploads/<path:filename>')
@login_required
def uploaded_file(filename):
    return send_from_directory(current_app.config['UPLOAD_FOLDER'], filename)
