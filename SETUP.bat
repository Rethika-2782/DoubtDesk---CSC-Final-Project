@echo off
echo ============================================
echo   DoubtDesk — Auto Setup Script
echo ============================================
echo.

echo [1/5] Creating virtual environment...
python -m venv venv
call venv\Scripts\activate.bat

echo.
echo [2/5] Installing dependencies...
pip install -r requirements.txt

echo.
echo [3/5] Creating MySQL database...
mysql -u root -pVaisara18327#! -e "CREATE DATABASE IF NOT EXISTS doubt_tracker_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"

echo.
echo [4/5] Running migrations...
python manage.py makemigrations
python manage.py migrate

echo.
echo [5/5] Creating superuser (admin)...
echo from django.contrib.auth import get_user_model; U = get_user_model(); U.objects.filter(username='admin').exists() or U.objects.create_superuser('admin', 'admin@doubtdesk.com', 'admin123') | python manage.py shell

echo.
echo ============================================
echo   SUCCESS! Starting server...
echo   Open: http://127.0.0.1:8000
echo   Admin: http://127.0.0.1:8000/admin
echo   Admin login: admin / admin123
echo ============================================
echo.
python manage.py runserver
pause
