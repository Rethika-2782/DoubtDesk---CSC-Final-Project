# DoubtDesk — Student Doubt Tracker
## CSE Mini Project | Django + MySQL

---

## ⚡ Quick Setup (Copy-paste these commands one by one)

Open the project folder in VS Code terminal and run:

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
mysql -u root -pVaisara18327#! -e "CREATE DATABASE IF NOT EXISTS doubt_tracker_db;"
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Then open: **http://127.0.0.1:8000**

Admin panel: **http://127.0.0.1:8000/admin**

---

## Pages
| URL | Page |
|-----|------|
| / | Dashboard |
| /students/ | All Students |
| /students/add/ | Add Student |
| /doubts/ | All Doubts |
| /doubts/raise/ | Raise Doubt |
| /admin/ | Admin Panel |
