# Getting Started Checklist ✅

## Pre-Setup Requirements
- [ ] Python 3.8+ installed
- [ ] pip package manager working
- [ ] Virtual environment support (or venv module)
- [ ] Text editor or IDE ready
- [ ] Terminal/Command prompt access

---

## Installation Steps

### 1. Environment Setup
- [ ] Create virtual environment: `python -m venv venv`
- [ ] Activate virtual environment:
  - Windows: `venv\Scripts\activate`
  - Mac/Linux: `source venv/bin/activate`
- [ ] Verify activation (you should see `(venv)` in terminal)

### 2. Install Dependencies
- [ ] Run: `pip install -r requirements.txt`
- [ ] Verify installation: `pip list`

### 3. Database Setup
- [ ] Run migrations: `python manage.py migrate`
- [ ] Verify db.sqlite3 created
- [ ] Check no errors in output

### 4. Create Admin Account
- [ ] Run: `python manage.py createsuperuser`
- [ ] Enter username (e.g., `admin`)
- [ ] Enter email (e.g., `admin@example.com`)
- [ ] Enter and confirm password
- [ ] Remember credentials for later

### 5. Optional: Load Sample Data
- [ ] Run Django shell: `python manage.py shell`
- [ ] Execute: `from sample_data import create_sample_data`
- [ ] Execute: `create_sample_data()`
- [ ] Exit shell: `exit()`
- [ ] Check for success message

### 6. Start Development Server
- [ ] Run: `python manage.py runserver`
- [ ] Verify no errors
- [ ] See message: "Starting development server at http://127.0.0.1:8000/"
- [ ] Keep terminal open (server must stay running)

---

## Accessing the Application

### In Web Browser
- [ ] Go to: `http://localhost:8000`
- [ ] You should see home page with statistics
- [ ] Check navbar loads correctly
- [ ] Verify responsive layout on different screen sizes

### Admin Panel
- [ ] Go to: `http://localhost:8000/admin`
- [ ] Login with credentials from step 4
- [ ] Verify admin panel loaded
- [ ] Browse tables: Users, Students, Assignments, etc.

### Try Sample Features (if data loaded)
- [ ] Go to Assignments page
- [ ] View "Fibonacci Sequence" assignment
- [ ] View test cases
- [ ] Click "Submit Code"
- [ ] Paste test code and submit
- [ ] Verify grading results appear

---

## Customization

### Create Your First Assignment
- [ ] Login as admin
- [ ] Go to Assignments → Create Assignment
- [ ] Fill in:
  - [ ] Title: "Hello Python"
  - [ ] Description: "Write a program that prints hello world"
  - [ ] Language: Python
  - [ ] Due Date: Set to tomorrow
  - [ ] Max Score: 100
- [ ] Click Create
- [ ] Go to admin panel → Test Cases
- [ ] Add test case:
  - [ ] Assignment: Select your assignment
  - [ ] Test Name: "Hello World Test"
  - [ ] Test Code: `print("Hello, World!")`
  - [ ] Expected Output: `Hello, World!`
  - [ ] Weight: 1
- [ ] Click Save

### Create Student Account
- [ ] Go to admin panel → Users → Add User
- [ ] Enter username and password
- [ ] Save
- [ ] Go to Students → Add Student
- [ ] Select the user
- [ ] Enter Student ID and Major
- [ ] Save

### Test Submission
- [ ] Logout (if admin)
- [ ] Login as student
- [ ] Go to Assignments
- [ ] Click on your assignment
- [ ] Click "Submit Solution"
- [ ] Paste code: `print("Hello, World!")`
- [ ] Click Submit
- [ ] Verify test passes
- [ ] Check feedback

---

## Verification Checklist

### Backend Working
- [ ] Server runs without errors
- [ ] Database created (db.sqlite3 exists)
- [ ] Admin panel accessible
- [ ] Models visible in admin
- [ ] Can create assignments
- [ ] Can add test cases
- [ ] Can create users/students

### Frontend Working
- [ ] Home page displays
- [ ] Navigation works
- [ ] Forms submit without errors
- [ ] Code editor accepts input
- [ ] Tables display correctly
- [ ] Responsive on mobile (test with browser tools)

### Features Working
- [ ] Code submission works
- [ ] Tests execute
- [ ] Grades calculate
- [ ] Results display
- [ ] Analytics show data
- [ ] Can view submissions

---

## Troubleshooting

### Server Won't Start
```bash
# Check Python version
python --version

# Verify in correct directory
dir  # (Windows) or ls  # (Mac/Linux)

# Check venv is activated
where python  # Should show venv path
```

### Port 8000 Already in Use
```bash
# Use different port
python manage.py runserver 8080

# Or kill process using port
# Windows: netstat -ano | findstr :8000
# Mac/Linux: lsof -i :8000
```

### Database Errors
```bash
# Reset database (WARNING: deletes all data)
rm db.sqlite3
python manage.py migrate

# Or fix migrations
python manage.py migrate --fake
```

### Import Errors
```bash
# Reinstall requirements
pip install --upgrade -r requirements.txt

# Verify Django installed
python -c "import django; print(django.__version__)"
```

### Static Files Missing
```bash
python manage.py collectstatic --clear --noinput
```

---

## Common Issues & Solutions

| Issue | Solution |
|-------|----------|
| ModuleNotFoundError | Activate virtual environment |
| Port already in use | Use different port: `runserver 8080` |
| Database locked | Delete db.sqlite3 and migrate again |
| Admin panel blank | Run migrations with `migrate` |
| CSS not loading | Run `collectstatic` |
| JavaScript errors | Check browser console (F12) |
| Slow performance | Disable DEBUG in production |

---

## Next Steps After Setup

1. **Read Documentation**
   - [ ] Review README.md
   - [ ] Read QUICKSTART.md
   - [ ] Check PROJECT_SUMMARY.md

2. **Explore Features**
   - [ ] Create assignments
   - [ ] Submit code
   - [ ] View analytics
   - [ ] Check plagiarism detection
   - [ ] Manage student profiles

3. **Customize for Your Needs**
   - [ ] Modify templates for branding
   - [ ] Update CSS colors/fonts
   - [ ] Add more test cases
   - [ ] Implement additional features
   - [ ] Configure email notifications

4. **Deploy to Production**
   - [ ] Use Docker for containerization
   - [ ] Configure PostgreSQL database
   - [ ] Set environment variables
   - [ ] Use Gunicorn as WSGI server
   - [ ] Set up Nginx reverse proxy
   - [ ] Enable HTTPS/SSL

---

## File Locations Reference

```
autograder/
├── manage.py ......................... Run commands here
├── requirements.txt .................. Dependencies
├── db.sqlite3 ........................ Database file
├── README.md ......................... Full documentation
├── QUICKSTART.md ..................... Quick reference
├── PROJECT_SUMMARY.md ................ Project overview
├── GETTING_STARTED.md ................ This file
│
├── autograder_project/
│   └── settings.py ................... Configuration
│
└── autograder_app/
    ├── views.py ...................... View logic
    ├── models.py ..................... Database models
    ├── admin.py ...................... Admin config
    ├── urls.py ....................... URL patterns
    ├── static/
    │   ├── css/style.css ............. Styling
    │   └── js/main.js ................ JavaScript
    └── templates/
        └── [all HTML files]
```

---

## Success Criteria

You'll know everything is working when:
- ✅ Server starts without errors
- ✅ Home page loads at localhost:8000
- ✅ Admin panel accessible at localhost:8000/admin
- ✅ Can login with admin credentials
- ✅ Can create assignment
- ✅ Can submit code
- ✅ Can see grading results
- ✅ Can view analytics
- ✅ Can check plagiarism

---

## Support Resources

### In Project
- README.md - Full documentation
- QUICKSTART.md - Quick guide
- Inline code comments
- Docstrings in functions

### Django Documentation
- https://docs.djangoproject.com
- https://www.djangoproject.com/

### Help Commands
```bash
# Django help
python manage.py help

# Specific command help
python manage.py help runserver

# Python help
python --version
python -c "import django; print(django.__version__)"
```

---

## Completion Timeline

| Step | Time | Status |
|------|------|--------|
| 1. Environment Setup | 2 min | ⏱️ |
| 2. Install Dependencies | 2 min | ⏱️ |
| 3. Database Setup | 1 min | ⏱️ |
| 4. Create Admin | 1 min | ⏱️ |
| 5. Load Sample Data | 1 min | ⏱️ |
| 6. Start Server | 1 min | ⏱️ |
| **Total** | **8 min** | ⏱️ |

---

**🎉 You're ready to use Code Auto-Grader!**

Once all items are checked, your system is ready to:
- Create assignments
- Manage students
- Grade submissions automatically
- Detect plagiarism
- View analytics
- Track progress

**Good luck! 🚀**
