# Hackathon Registration System

A comprehensive web application built with Flask for managing hackathon registrations, team formations, project submissions, and administrative notices.

## Features

### User Management
- User registration and authentication
- Profile management with password updates
- Role-based access (participants and admins)

### Team Management
- Create solo or team participations
- Invite team members via email
- Team captain privileges for updates
- Team member management (add/remove)

### Project Submission
- Submit projects with title, domain, and abstract
- Upload blueprint files and code files
- Include video links
- Update project information

### Administrative Features
- Post and manage notices
- View all registrations and submissions
- User and team statistics

### File Uploads
- Secure file upload for blueprints and code
- Organized storage in static/uploads directory
- File size limits (16MB max)

## Tech Stack

- **Backend**: Flask 2.3.3
- **Database**: PostgreSQL (with SQLAlchemy ORM)
- **Authentication**: Flask-Login
- **Forms**: Flask-WTF with WTForms
- **Email**: Flask-Mail
- **Frontend**: HTML templates with Bootstrap (assumed)
- **Deployment**: Vercel-ready configuration

## Installation

### Prerequisites
- Python 3.8+
- PostgreSQL database
- Git

### Setup Steps

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd hackathon-registration-system
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Configuration**
   Create a `.env` file in the root directory:
   ```env
   SECRET_KEY=your-secret-key-here
   MAIL_USERNAME=your-email@gmail.com
   MAIL_PASSWORD=your-app-password
   MAIL_DEFAULT_SENDER=your-email@gmail.com
   ```

5. **Database Setup**
   - Create a PostgreSQL database
   - Update `config.py` with your database URI:
     ```python
     SQLALCHEMY_DATABASE_URI = 'postgresql://username:password@localhost/dbname'
     ```

6. **Run the application**
   ```bash
   python app.py
   ```

   The application will be available at `http://localhost:5000`

## Database Models

- **User**: Stores participant information
- **Team**: Manages team formations
- **TeamMember**: Handles team memberships and invitations
- **Project**: Contains project submissions
- **Notice**: Administrative announcements

## Usage

### For Participants
1. **Register**: Create an account with personal details
2. **Login**: Access the dashboard
3. **Create Team**: Form a team or participate solo
4. **Submit Project**: Upload project details and files
5. **View Notices**: Stay updated with announcements

### For Admins
1. **Post Notices**: Create and manage announcements
2. **Monitor Registrations**: View user and team statistics
3. **Manage Content**: Oversee project submissions

## File Structure

```
hackathon-registration-system/
│
├── app.py                 # Main application file
├── config.py              # Configuration settings
├── models.py              # Database models
├── forms.py               # WTForms definitions
├── requirements.txt       # Python dependencies
├── runtime.txt            # Python version for deployment
├── vercel.json            # Vercel deployment config
├── wsgi.py                # WSGI entry point
│
├── routes/
│   └── main.py            # Main application routes
│
├── templates/             # HTML templates
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── create_team.html
│   └── ...
│
├── static/
│   └── uploads/           # File upload directory
│       ├── blueprints/
│       └── code/
│
└── README.md              # This file
```

## API Endpoints

- `GET /` - Home page
- `GET/POST /register` - User registration
- `GET/POST /login` - User login
- `GET /logout` - User logout
- `GET /dashboard` - User dashboard
- `GET/POST /profile` - Profile management
- `GET/POST /create_team` - Team creation
- `GET /team_info` - Team information
- `GET/POST /submit_project` - Project submission
- `GET /project_info` - Project details
- `GET /notices` - View notices

## Deployment

### Vercel Deployment
1. Connect your GitHub repository to Vercel
2. Set environment variables in Vercel dashboard
3. Deploy automatically on push

### Local Development
- Use `python app.py` for development server
- Access at `http://localhost:5000`

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## Security Features

- CSRF protection enabled
- Secure password hashing
- File upload validation
- SQL injection prevention via SQLAlchemy
- Session management with Flask-Login

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For support or questions, please open an issue in the repository.
