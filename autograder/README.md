# Code Auto-Grader for Programming Assignments

A comprehensive Django-based online tool for automated testing and grading of student Python assignments with advanced features including plagiarism detection and analytics.

## Features

✅ **Automated Code Testing**
- Automatic test execution against predefined test cases
- Real-time feedback to students
- Support for multiple programming languages (Python, JavaScript)

✅ **Grading Engine**
- Weighted test case scoring
- Detailed test result reporting
- Automatic feedback generation

✅ **Plagiarism Detection**
- Code similarity analysis using multiple algorithms
- Structural code comparison
- Flagging of suspicious submissions

✅ **Analytics Dashboard**
- Assignment performance metrics
- Score distribution analysis
- Test case performance tracking
- Student statistics and trends
- Submission trends and patterns

✅ **User Management**
- Student and instructor accounts
- Role-based access control
- Student profile management

✅ **Responsive UI**
- Clean, modern interface
- Mobile-friendly design
- Real-time grading feedback

## Project Structure

```
autograder/
├── manage.py                           # Django management script
├── requirements.txt                    # Python dependencies
├── autograder_project/                # Django project settings
│   ├── __init__.py
│   ├── asgi.py                        # ASGI configuration
│   ├── wsgi.py                        # WSGI configuration
│   ├── settings.py                    # Django settings
│   └── urls.py                        # URL routing
└── autograder_app/                    # Main application
    ├── admin.py                       # Admin panel configuration
    ├── models.py                      # Database models
    ├── views.py                       # View logic
    ├── urls.py                        # App URLs
    ├── migrations/                    # Database migrations
    ├── static/
    │   ├── css/
    │   │   └── style.css             # Main stylesheet
    │   └── js/
    │       └── main.js               # JavaScript functionality
    ├── templates/
    │   ├── base.html                 # Base template
    │   ├── home.html                 # Home page
    │   ├── assignments/              # Assignment templates
    │   ├── submissions/              # Submission templates
    │   ├── analytics/                # Analytics templates
    │   ├── plagiarism/               # Plagiarism templates
    │   ├── profile/                  # Profile templates
    │   └── auth/                     # Authentication templates
    └── utils/
        ├── grading_engine.py         # Code execution & grading
        ├── plagiarism_detector.py    # Plagiarism detection
        └── analytics_engine.py       # Analytics calculations
```

## Installation

### Prerequisites
- Python 3.8+
- pip
- Virtual environment (recommended)

### Setup Instructions

1. **Clone or navigate to the project directory**
   ```bash
   cd autograder
   ```

2. **Create and activate virtual environment**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate
   
   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations**
   ```bash
   python manage.py migrate
   ```

5. **Create superuser (admin account)**
   ```bash
   python manage.py createsuperuser
   ```

6. **Start development server**
   ```bash
   python manage.py runserver
   ```

7. **Access the application**
   - Main site: http://localhost:8000
   - Admin panel: http://localhost:8000/admin

## Database Models

### User Models
- **Student**: Student profile information (ID, major, GPA)
- **User**: Django built-in user model for authentication

### Assignment Models
- **Assignment**: Course assignments with instructions and metadata
- **TestCase**: Test cases associated with assignments
- **Submission**: Student code submissions
- **GradingAnalytics**: Analytics data for assignments
- **PlagiarismResult**: Plagiarism detection results

## Core Features

### Grading Engine (`utils/grading_engine.py`)
- **CodeExecutor**: Safely executes Python code
- **GradingEngine**: Main grading logic with test execution
- Handles syntax errors and runtime exceptions
- Generates detailed feedback

### Plagiarism Detector (`utils/plagiarism_detector.py`)
- **PlagiarismDetector**: Detects code similarity
- Multiple detection methods:
  - Line-by-line comparison using difflib
  - AST (Abstract Syntax Tree) analysis
  - Structural similarity detection
- Configurable similarity threshold (default: 75%)

### Analytics Engine (`utils/analytics_engine.py`)
- **AnalyticsEngine**: Calculates assignment and student statistics
- Score distribution analysis
- Test case performance metrics
- Submission trend analysis
- Student performance tracking

## API Endpoints

### Assignments
- `GET /assignments/` - List assignments
- `GET /assignments/<id>/` - View assignment details
- `POST /assignments/create/` - Create assignment (instructor only)

### Submissions
- `POST /assignments/<id>/submit/` - Submit code
- `GET /submissions/<id>/` - View submission results
- `GET /assignments/<id>/submissions/` - List submissions (instructor only)

### Analytics
- `GET /assignments/<id>/analytics/` - View analytics dashboard
- `GET /student/statistics/` - View personal statistics

### Plagiarism
- `GET /assignments/<id>/plagiarism/` - Check for plagiarism
- `GET /assignments/<id>/plagiarism-results/` - View plagiarism results

### API (AJAX)
- `POST /api/submit-code/` - Submit code via AJAX

## Usage

### For Students

1. **View Assignments**
   - Navigate to Assignments page
   - View assignment details and test cases

2. **Submit Code**
   - Click "Submit Code" button
   - Paste or write your code
   - Submit for automatic grading

3. **View Results**
   - See test results immediately
   - Review detailed feedback
   - Check score and comments

4. **Track Progress**
   - View personal statistics
   - See score trends
   - Monitor submission history

### For Instructors

1. **Create Assignments**
   - Create new assignments with instructions
   - Add weighted test cases
   - Set visibility (visible/hidden tests)

2. **Monitor Submissions**
   - View all student submissions
   - Check grading status
   - Review individual submissions

3. **Analyze Performance**
   - View analytics dashboard
   - Check score distribution
   - Monitor test case performance

4. **Detect Plagiarism**
   - Run plagiarism detection
   - View similarity scores
   - Flag suspicious submissions

## Configuration

### Settings (autograder_project/settings.py)
- Database: SQLite (default)
- Debug: True (change for production)
- Allowed Hosts: ['*'] (configure for production)
- SECRET_KEY: Change in production

### Grading Engine Settings
- **MAX_EXECUTION_TIME**: 10 seconds (prevent infinite loops)
- **MAX_OUTPUT_SIZE**: 10,000 characters
- **SIMILARITY_THRESHOLD**: 75% (plagiarism flag)

## Testing

### Run Tests
```bash
python manage.py test autograder_app
```

### Test Submission Manually
1. Create assignment and test case
2. Submit code via web interface
3. Verify grading results

## File Descriptions

| File | Purpose |
|------|---------|
| `models.py` | Database schema definitions |
| `views.py` | Request handlers and business logic |
| `urls.py` | URL routing configuration |
| `admin.py` | Admin panel configuration |
| `grading_engine.py` | Code execution and test running |
| `plagiarism_detector.py` | Code similarity analysis |
| `analytics_engine.py` | Statistics and analytics |
| `style.css` | Responsive styling |
| `main.js` | Frontend interactivity |

## Security Considerations

1. **Code Execution**
   - Code runs with execution timeout
   - Limited output size to prevent memory issues
   - Consider using containers/sandboxing for production

2. **User Authentication**
   - CSRF protection enabled
   - Session-based authentication
   - Password validation

3. **Production Deployment**
   - Change SECRET_KEY
   - Set DEBUG = False
   - Configure allowed hosts
   - Use environment variables for sensitive data

## Future Enhancements

- [ ] Docker containerization for secure code execution
- [ ] Support for additional programming languages
- [ ] Real-time collaborative editor
- [ ] Advanced plagiarism detection (AST-based)
- [ ] Email notifications for submissions
- [ ] Leaderboards and gamification
- [ ] Code review and peer feedback
- [ ] Mobile app
- [ ] Integration with Git repositories

## Troubleshooting

### Database Errors
```bash
python manage.py migrate --run-syncdb
```

### Static Files Not Loading
```bash
python manage.py collectstatic
```

### Permission Errors
- Ensure user is staff for instructor features
- Check user permissions in admin panel

## Support

For issues or questions:
1. Check the admin panel for logs
2. Review Django debug page
3. Check console for JavaScript errors
4. Review test case output

## License

This project is for educational purposes.

## Authors

Created for Python Final Project
