@echo off
echo Setting up Django Backend for Tips App...

echo Creating virtual environment...
python -m venv venv

echo Activating virtual environment...
call venv\Scripts\activate

echo Installing dependencies...
pip install -r requirements.txt

echo Creating migrations...
python manage.py makemigrations

echo Running migrations...
python manage.py migrate

echo Populating sample data...
python manage.py populate_sample_data

echo Setup complete! 
echo.
echo To start the server, run:
echo   venv\Scripts\activate
echo   python manage.py runserver
echo.
echo The API will be available at: http://localhost:8000/api/
pause
