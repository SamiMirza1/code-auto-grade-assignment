# 🚀 Production Deployment Guide

This guide covers deploying Code Auto-Grader to production environments.

---

## Deployment Options

### Option 1: Docker (Recommended)
**Best for**: Cloud platforms, scalability, consistent environments
**Time**: 10 minutes
**Difficulty**: Easy

### Option 2: Traditional Server
**Best for**: Existing infrastructure
**Time**: 20 minutes
**Difficulty**: Medium

### Option 3: Cloud Platforms
**Best for**: AWS, Heroku, DigitalOcean
**Time**: 15-30 minutes
**Difficulty**: Medium

---

## Pre-Deployment Checklist

- [ ] Update `SECRET_KEY` in `settings.py`
- [ ] Set `DEBUG = False` in `settings.py`
- [ ] Configure `ALLOWED_HOSTS`
- [ ] Setup PostgreSQL database
- [ ] Configure email settings
- [ ] Update `.env` file with production values
- [ ] Run tests: `python manage.py test`
- [ ] Check Django: `python manage.py check --deploy`
- [ ] Collect static files: `python manage.py collectstatic`
- [ ] Run migrations: `python manage.py migrate`

---

## Option 1: Docker Deployment

### Prerequisites
- Docker installed
- Docker Compose installed
- PostgreSQL (via Docker or external)

### Step 1: Update Configuration

Create `.env.production`:
```env
SECRET_KEY=generate-secure-key-here
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
DATABASE_ENGINE=django.db.backends.postgresql
DATABASE_NAME=autograder
DATABASE_USER=autograder
DATABASE_PASSWORD=secure-password
DATABASE_HOST=db
DATABASE_PORT=5432
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=app-password
```

### Step 2: Update Dockerfile

Edit `Dockerfile` for production:
```dockerfile
FROM python:3.10-slim

ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

WORKDIR /app

RUN apt-get update && apt-get install -y \
    gcc postgresql-client && \
    rm -rf /var/lib/apt/lists/*

COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt gunicorn

COPY . /app/

RUN python manage.py collectstatic --noinput
RUN useradd -m -u 1000 appuser && chown -R appuser:appuser /app
USER appuser

EXPOSE 8000

CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "4", "--timeout", "120", "autograder_project.wsgi"]
```

### Step 3: Docker Compose Production

Update `docker-compose.yml`:
```yaml
version: '3.8'

services:
  postgres:
    image: postgres:13-alpine
    environment:
      POSTGRES_DB: ${DATABASE_NAME}
      POSTGRES_USER: ${DATABASE_USER}
      POSTGRES_PASSWORD: ${DATABASE_PASSWORD}
    volumes:
      - postgres_data:/var/lib/postgresql/data
    restart: always

  web:
    build: .
    command: >
      sh -c "python manage.py migrate &&
             gunicorn -b 0.0.0.0:8000 --workers 4 autograder_project.wsgi"
    ports:
      - "8000:8000"
    depends_on:
      - postgres
    env_file:
      - .env.production
    restart: always
    volumes:
      - static_volume:/app/staticfiles

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf:ro
      - static_volume:/app/staticfiles:ro
      - ./ssl:/etc/nginx/ssl:ro
    depends_on:
      - web
    restart: always

volumes:
  postgres_data:
  static_volume:
```

### Step 4: Nginx Configuration

Create `nginx.conf`:
```nginx
user nginx;
worker_processes auto;
error_log /var/log/nginx/error.log warn;
pid /var/run/nginx.pid;

events {
    worker_connections 1024;
}

http {
    include /etc/nginx/mime.types;
    default_type application/octet-stream;

    log_format main '$remote_addr - $remote_user [$time_local] "$request" '
                    '$status $body_bytes_sent "$http_referer" '
                    '"$http_user_agent" "$http_x_forwarded_for"';

    access_log /var/log/nginx/access.log main;

    sendfile on;
    tcp_nopush on;
    tcp_nodelay on;
    keepalive_timeout 65;
    types_hash_max_size 2048;

    # Gzip compression
    gzip on;
    gzip_vary on;
    gzip_proxied any;
    gzip_comp_level 6;
    gzip_types text/plain text/css text/xml text/javascript 
               application/json application/javascript application/xml+rss 
               application/rss+xml font/truetype font/opentype 
               application/vnd.ms-fontobject image/svg+xml;

    upstream django {
        server web:8000;
    }

    server {
        listen 80;
        server_name yourdomain.com www.yourdomain.com;
        charset utf-8;

        # Redirect HTTP to HTTPS
        return 301 https://$server_name$request_uri;
    }

    server {
        listen 443 ssl http2;
        server_name yourdomain.com www.yourdomain.com;
        charset utf-8;

        # SSL configuration
        ssl_certificate /etc/nginx/ssl/cert.pem;
        ssl_certificate_key /etc/nginx/ssl/key.pem;
        ssl_protocols TLSv1.2 TLSv1.3;
        ssl_ciphers HIGH:!aNULL:!MD5;

        client_max_body_size 10M;

        # Static files
        location /static/ {
            alias /app/staticfiles/;
            expires 30d;
            add_header Cache-Control "public, immutable";
        }

        # Media files
        location /media/ {
            alias /app/media/;
            expires 7d;
        }

        # Django application
        location / {
            proxy_pass http://django;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;
            proxy_redirect off;
        }
    }
}
```

### Step 5: Deploy

```bash
# Build and start containers
docker-compose -f docker-compose.yml up -d

# Create superuser
docker-compose exec web python manage.py createsuperuser

# Check logs
docker-compose logs -f web
```

---

## Option 2: Traditional Server Deployment

### Prerequisites
- Linux server (Ubuntu 20.04+)
- Python 3.8+
- PostgreSQL
- Nginx
- Supervisor (process manager)

### Step 1: Server Setup

```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install dependencies
sudo apt install -y python3-pip python3-venv postgresql nginx supervisor

# Create application user
sudo useradd -m -s /bin/bash autograder
sudo su - autograder
```

### Step 2: Application Setup

```bash
# Clone or upload project
git clone <repo-url> autograder
cd autograder

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
pip install gunicorn

# Create .env file with production settings
cp .env.example .env
# Edit .env with production values
nano .env

# Collect static files
python manage.py collectstatic --noinput

# Run migrations
python manage.py migrate
python manage.py createsuperuser
```

### Step 3: Supervisor Configuration

Create `/etc/supervisor/conf.d/autograder.conf`:
```ini
[program:autograder]
directory=/home/autograder/autograder
command=/home/autograder/autograder/venv/bin/gunicorn --workers 4 --bind 127.0.0.1:8000 autograder_project.wsgi
user=autograder
autostart=true
autorestart=true
redirect_stderr=true
stdout_logfile=/var/log/autograder.log
environment=PATH="/home/autograder/autograder/venv/bin"
```

```bash
# Start supervisor service
sudo supervisorctl reread
sudo supervisorctl update
sudo supervisorctl start autograder
```

### Step 4: Nginx Configuration

Create `/etc/nginx/sites-available/autograder`:
```nginx
upstream autograder {
    server 127.0.0.1:8000;
}

server {
    listen 80;
    server_name yourdomain.com www.yourdomain.com;
    
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name yourdomain.com www.yourdomain.com;

    ssl_certificate /etc/letsencrypt/live/yourdomain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/yourdomain.com/privkey.pem;

    client_max_body_size 10M;

    location /static/ {
        alias /home/autograder/autograder/staticfiles/;
    }

    location /media/ {
        alias /home/autograder/autograder/media/;
    }

    location / {
        proxy_pass http://autograder;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

```bash
# Enable site
sudo ln -s /etc/nginx/sites-available/autograder /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

### Step 5: SSL Certificate

```bash
# Install Certbot
sudo apt install -y certbot python3-certbot-nginx

# Get certificate
sudo certbot certonly --nginx -d yourdomain.com -d www.yourdomain.com

# Auto-renewal
sudo systemctl enable certbot.timer
```

---

## Option 3: Heroku Deployment

### Prerequisites
- Heroku account
- Heroku CLI installed

### Step 1: Create Procfile

Create `Procfile`:
```
web: gunicorn autograder_project.wsgi --log-file -
release: python manage.py migrate
```

### Step 2: Create Heroku App

```bash
heroku login
heroku create your-app-name
```

### Step 3: Configure Environment

```bash
heroku config:set SECRET_KEY="your-secret-key"
heroku config:set DEBUG=False
heroku config:set ALLOWED_HOSTS="your-app-name.herokuapp.com"
heroku config:set DATABASE_URL="your-postgresql-url"
```

### Step 4: Add PostgreSQL

```bash
heroku addons:create heroku-postgresql:standard-0
```

### Step 5: Deploy

```bash
git push heroku main
heroku run python manage.py createsuperuser
heroku open
```

---

## Post-Deployment

### Monitoring
```bash
# Check application health
curl https://yourdomain.com/
curl https://yourdomain.com/admin/

# View logs
docker-compose logs -f web  # Docker
sudo tail -f /var/log/autograder.log  # Traditional
heroku logs --tail  # Heroku
```

### Backup
```bash
# Database backup
pg_dump autograder > backup.sql

# Restore
psql autograder < backup.sql
```

### Updates
```bash
# Pull latest code
git pull origin main

# Collect static files
python manage.py collectstatic --noinput

# Run migrations
python manage.py migrate

# Restart application
docker-compose restart web  # Docker
sudo supervisorctl restart autograder  # Traditional
git push heroku main  # Heroku
```

---

## Security Checklist

- [ ] Change SECRET_KEY to random string (50+ characters)
- [ ] Set DEBUG = False
- [ ] Configure ALLOWED_HOSTS with actual domains
- [ ] Enable HTTPS/SSL
- [ ] Setup firewall rules
- [ ] Configure database password
- [ ] Setup email with authentication
- [ ] Configure CSRF_TRUSTED_ORIGINS
- [ ] Enable security headers
- [ ] Setup logging and monitoring
- [ ] Regular backups enabled
- [ ] Update dependencies regularly
- [ ] Monitor error logs
- [ ] Setup rate limiting

---

## Performance Optimization

### Settings
```python
# settings.py
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'CONN_MAX_AGE': 600,
    }
}

CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.redis.RedisCache',
        'LOCATION': 'redis://127.0.0.1:6379/1',
        'OPTIONS': {
            'CLIENT_CLASS': 'django_redis.client.DefaultClient',
        },
        'KEY_PREFIX': 'autograder',
        'TIMEOUT': 300
    }
}
```

### Database Indexing
```python
# models.py
class Submission(models.Model):
    # ... fields ...
    
    class Meta:
        indexes = [
            models.Index(fields=['assignment', '-submission_time']),
            models.Index(fields=['student', 'status']),
        ]
```

---

## Troubleshooting

### Application Won't Start
1. Check logs: `docker-compose logs web`
2. Verify migrations: `python manage.py migrate`
3. Check SECRET_KEY configuration
4. Verify database connection

### Static Files Not Loading
1. Collect static files: `python manage.py collectstatic`
2. Check Nginx configuration
3. Verify file permissions
4. Check static file path in settings

### Database Errors
1. Check database credentials
2. Verify PostgreSQL is running
3. Run migrations
4. Check database logs

### Email Not Working
1. Verify email credentials
2. Check email settings in .env
3. Test SMTP connection
4. Check firewall rules

---

## Maintenance

### Weekly
- [ ] Check application logs
- [ ] Monitor server resources
- [ ] Test backup restoration

### Monthly
- [ ] Update dependencies: `pip list --outdated`
- [ ] Review security advisories
- [ ] Check database optimization
- [ ] Verify backups

### Quarterly
- [ ] Full security audit
- [ ] Performance optimization review
- [ ] Capacity planning

---

## Support

For deployment issues:
1. Check [README.md](README.md)
2. Review Dockerfile and docker-compose
3. Check application logs
4. Verify configuration files
5. Test locally first

---

**Deployment Ready! 🚀**
