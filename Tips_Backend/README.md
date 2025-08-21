# Tips Backend - Django REST API

A Django REST API backend for the Arogya mobile health tips application.

## Features

- **Health Tips Management**: CRUD operations for health tips
- **Category Management**: Organize tips by health categories
- **Search & Filter**: Search tips by title, content, or category
- **REST API**: Full RESTful API with JSON responses
- **CORS Support**: Configured for React Native frontend
- **Admin Interface**: Django admin for easy content management

## API Endpoints

### Tips
- `GET /api/tips/` - List all active tips (with pagination, search, filtering)
- `POST /api/tips/` - Create a new tip
- `GET /api/tips/{id}/` - Get a specific tip
- `PUT /api/tips/{id}/` - Update a specific tip
- `DELETE /api/tips/{id}/` - Delete a specific tip

### Categories
- `GET /api/categories/` - List all categories
- `POST /api/categories/` - Create a new category
- `GET /api/categories/{id}/` - Get a specific category
- `PUT /api/categories/{id}/` - Update a specific category
- `DELETE /api/categories/{id}/` - Delete a specific category
- `GET /api/categories/{id}/tips/` - Get all tips for a category

### Statistics
- `GET /api/stats/` - Get health statistics (total tips, categories, etc.)

## Setup Instructions

### Prerequisites
- Python 3.8+
- pip

### Installation

1. **Navigate to the backend directory**:
   ```bash
   cd Tips_Backend
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**:
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Create environment file**:
   ```bash
   copy .env.example .env
   ```
   Edit `.env` and set your `SECRET_KEY`

6. **Run migrations**:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

7. **Create a superuser** (optional):
   ```bash
   python manage.py createsuperuser
   ```

8. **Populate sample data**:
   ```bash
   python manage.py populate_sample_data
   ```

9. **Run the development server**:
   ```bash
   python manage.py runserver
   ```

The API will be available at `http://localhost:8000/api/`

## Frontend Integration

The backend is configured to work with the React Native frontend:
- CORS is enabled for `localhost:8081` (Expo default)
- API base URL should be `http://localhost:8000/api` (or `http://10.0.2.2:8000/api` for Android emulator)

## Admin Interface

Access the Django admin at `http://localhost:8000/admin/` to manage tips and categories through a web interface.

## API Usage Examples

### Get all tips
```bash
curl http://localhost:8000/api/tips/
```

### Create a new tip
```bash
curl -X POST http://localhost:8000/api/tips/ \
  -H "Content-Type: application/json" \
  -d '{"title": "Stay Hydrated", "content": "Drink water regularly throughout the day.", "category": 1}'
```

### Search tips
```bash
curl "http://localhost:8000/api/tips/?search=water"
```

### Filter by category
```bash
curl "http://localhost:8000/api/tips/?category=nutrition"
```

## Models

### Tip
- `id`: Auto-generated primary key
- `title`: Title of the health tip
- `content`: Detailed content of the tip
- `category`: Foreign key to Category (optional)
- `is_active`: Boolean to show/hide tips
- `created_at`: Auto-generated creation timestamp
- `updated_at`: Auto-generated update timestamp

### Category
- `id`: Auto-generated primary key
- `name`: Category name (unique)
- `description`: Category description
- `icon`: Icon name/path for frontend
- `created_at`: Auto-generated creation timestamp
- `updated_at`: Auto-generated update timestamp

## Testing

Run tests with:
```bash
python manage.py test
```

## Production Deployment

For production deployment:
1. Set `DEBUG=False` in settings
2. Configure a production database (PostgreSQL recommended)
3. Set up proper static file serving
4. Use a WSGI server like Gunicorn
5. Configure proper CORS origins
