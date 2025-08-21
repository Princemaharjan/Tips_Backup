import os
import django

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tips_backend.settings')
django.setup()

from django.contrib.auth.models import User
from tips.models import Tip

# Create superuser
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
    print("✓ Superuser created: username=admin, password=admin123")
else:
    print("✓ Superuser already exists")

# Create sample tips
sample_tips = [
    {
        'title': 'Stay Hydrated',
        'content': 'Drink at least 8 glasses of water daily to maintain proper hydration and support overall health.'
    },
    {
        'title': 'Exercise Daily',
        'content': '30 minutes of physical activity daily can significantly improve your cardiovascular health and energy levels.'
    },
    {
        'title': 'Eat Fresh Fruits',
        'content': 'Include 2-3 servings of fresh fruits in your daily diet for essential vitamins and minerals.'
    },
    {
        'title': 'Get Adequate Sleep',
        'content': 'Aim for 7-8 hours of quality sleep each night to support mental and physical recovery.'
    },
    {
        'title': 'Practice Deep Breathing',
        'content': 'Take 5-10 minutes daily for deep breathing exercises to reduce stress and improve focus.'
    },
    {
        'title': 'Wash Hands Regularly',
        'content': 'Wash your hands with soap for at least 20 seconds to prevent the spread of germs and infections.'
    }
]

for tip_data in sample_tips:
    tip, created = Tip.objects.get_or_create(
        title=tip_data['title'],
        defaults={'content': tip_data['content']}
    )
    if created:
        print(f"✓ Created tip: {tip.title}")

print(f"\n✓ Total tips in database: {Tip.objects.count()}")
print("\nAdmin panel access:")
print("URL: http://127.0.0.1:8000/admin/")
print("Username: admin")
print("Password: admin123")
