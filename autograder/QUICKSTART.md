# Quick Start Guide - Code Auto-Grader

## 5-Minute Setup

### Step 1: Install Dependencies
```bash
cd autograder
pip install -r requirements.txt
```

### Step 2: Initialize Database
```bash
python manage.py migrate
```

### Step 3: Create Admin Account
```bash
python manage.py createsuperuser
# Enter username: admin
# Enter email: admin@example.com
# Enter password: (your choice)
```

### Step 4: Load Sample Data (Optional)
```bash
python manage.py shell
>>> from sample_data import create_sample_data
>>> create_sample_data()
>>> exit()
```

### Step 5: Run Server
```bash
python manage.py runserver
```

### Step 6: Access Application
- **Main Site**: http://localhost:8000
- **Admin Panel**: http://localhost:8000/admin
- **Login**: Use admin credentials created in Step 3

---

## Quick Test

### Create Assignment
1. Log in as admin
2. Go to Assignments → Create Assignment
3. Fill in:
   - Title: "Hello World"
   - Description: "Print hello world"
   - Language: Python
   - Due Date: Set to tomorrow
   - Max Score: 100
4. Click Create

### Add Test Case
1. In admin panel, go to Test Cases → Add Test Case
2. Select the assignment
3. Fill in:
   - Test Name: "Hello World Test"
   - Test Code: `print("Hello, World!")`
   - Expected Output: `Hello, World!`
   - Weight: 1
4. Click Save

### Submit Code
1. Go to home page
2. Click on the assignment
3. Click "Submit Solution"
4. Paste code: `print("Hello, World!")`
5. Click Submit
6. See results immediately!

---

## Useful Commands

### Database Management
```bash
# Reset database (WARNING: deletes all data)
python manage.py flush

# Create new migration
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# View database shell
python manage.py dbshell
```

### Admin Commands
```bash
# Create admin user
python manage.py createsuperuser

# Create normal user
python manage.py shell
>>> from django.contrib.auth.models import User
>>> User.objects.create_user('username', 'email@example.com', 'password')
>>> exit()
```

### Development
```bash
# Run development server on different port
python manage.py runserver 8080

# Run tests
python manage.py test autograder_app

# Check for issues
python manage.py check
```

---

## Default Accounts

After running `create_sample_data()`:

**Instructor Account**
- Username: `instructor`
- Password: `instructor123`

**Student Accounts**
- Username: `student1`, `student2`, `student3`
- (Create passwords in admin panel)

---

## File Structure Quick Reference

```
autograder/
├── manage.py                 # Main management script
├── requirements.txt         # Install with: pip install -r requirements.txt
├── README.md               # Full documentation
├── Dockerfile              # Docker configuration
├── docker-compose.yml      # Docker compose setup
│
├── autograder_project/     # Project settings
│   ├── settings.py         # Main configuration
│   └── urls.py             # URL routing
│
└── autograder_app/         # Main application
    ├── models.py           # Database schema
    ├── views.py            # Business logic
    ├── urls.py             # App URLs
    ├── admin.py            # Admin configuration
    │
    ├── utils/
    │   ├── grading_engine.py      # Code execution
    │   ├── plagiarism_detector.py # Plagiarism checking
    │   └── analytics_engine.py    # Statistics
    │
    ├── templates/          # HTML pages
    │   ├── home.html
    │   ├── assignments/
    │   ├── submissions/
    │   ├── analytics/
    │   └── plagiarism/
    │
    └── static/             # CSS & JavaScript
        ├── css/style.css
        └── js/main.js
```

---

## Troubleshooting

### Port 8000 Already in Use
```bash
python manage.py runserver 8080
```

### Import Errors
```bash
# Verify virtual environment is activated
# Reinstall requirements
pip install --upgrade -r requirements.txt
```

### Database Locked
```bash
# Delete db.sqlite3 and restart
rm db.sqlite3
python manage.py migrate
```

### Static Files Missing
```bash
python manage.py collectstatic
```

---

## Next Steps

1. **Read full README.md** for detailed information
2. **Explore admin panel** at /admin
3. **Create assignments** with test cases
4. **Submit test code** and see it auto-grade
5. **Check analytics** to see student performance
6. **Run plagiarism detection** to find similar submissions

---

## Tips

- ✅ Use `.gitignore` to avoid committing sensitive files
- ✅ Change `SECRET_KEY` in settings.py for production
- ✅ Set `DEBUG = False` before deploying
- ✅ Use PostgreSQL instead of SQLite for production
- ✅ Configure email for notifications
- ✅ Use environment variables for secrets

---

Enjoy your auto-grader! 🎓
