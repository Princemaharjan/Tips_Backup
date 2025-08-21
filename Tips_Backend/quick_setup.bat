@echo off
echo Installing Django dependencies...
pip install Django djangorestframework django-cors-headers

echo Creating database...
python manage.py migrate

echo Starting Django server...
python manage.py runserver 8000

pause
