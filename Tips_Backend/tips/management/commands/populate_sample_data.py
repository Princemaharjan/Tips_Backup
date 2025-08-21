from django.core.management.base import BaseCommand
from tips.models import Category, Tip


class Command(BaseCommand):
    help = 'Populate the database with sample health tips and categories'

    def handle(self, *args, **options):
        self.stdout.write('Creating sample categories and tips...')

        # Create categories
        categories_data = [
            {'name': 'Nutrition', 'description': 'Tips about healthy eating and nutrition', 'icon': 'nutrition'},
            {'name': 'Hygiene', 'description': 'Personal hygiene and cleanliness tips', 'icon': 'hygiene'},
            {'name': 'Child Health', 'description': 'Health tips for children and babies', 'icon': 'child_health'},
            {'name': 'Mental Health', 'description': 'Mental wellness and stress management', 'icon': 'mental_health'},
            {'name': 'First Aid', 'description': 'Emergency first aid procedures', 'icon': 'first_aid'},
            {'name': 'Seasonal Diseases', 'description': 'Prevention of seasonal illnesses', 'icon': 'seasonal_diseases'},
        ]

        categories = {}
        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults={
                    'description': cat_data['description'],
                    'icon': cat_data['icon']
                }
            )
            categories[cat_data['name']] = category
            if created:
                self.stdout.write(f'Created category: {category.name}')

        # Create sample tips
        tips_data = [
            {
                'title': 'Drink Plenty of Water',
                'content': 'Drink at least 8-10 glasses of water daily to stay hydrated and maintain good health. Water helps in digestion, circulation, and temperature regulation.',
                'category': 'Nutrition'
            },
            {
                'title': 'Eat Fresh Fruits Daily',
                'content': 'Include at least 2-3 servings of fresh fruits in your daily diet. Fruits provide essential vitamins, minerals, and fiber for optimal health.',
                'category': 'Nutrition'
            },
            {
                'title': 'Wash Hands Regularly',
                'content': 'Wash your hands with soap and water for at least 20 seconds, especially before eating and after using the restroom to prevent infections.',
                'category': 'Hygiene'
            },
            {
                'title': 'Brush Teeth Twice Daily',
                'content': 'Brush your teeth at least twice a day with fluoride toothpaste to maintain oral hygiene and prevent dental problems.',
                'category': 'Hygiene'
            },
            {
                'title': 'Regular Sleep Schedule for Children',
                'content': 'Ensure children get 9-11 hours of sleep daily with a consistent bedtime routine for proper growth and development.',
                'category': 'Child Health'
            },
            {
                'title': 'Vaccination Schedule',
                'content': 'Follow the recommended vaccination schedule for children to protect them from preventable diseases.',
                'category': 'Child Health'
            },
            {
                'title': 'Practice Deep Breathing',
                'content': 'Take 5-10 minutes daily for deep breathing exercises to reduce stress and improve mental clarity.',
                'category': 'Mental Health'
            },
            {
                'title': 'Stay Connected with Friends',
                'content': 'Maintain social connections and spend quality time with friends and family for better mental health.',
                'category': 'Mental Health'
            },
            {
                'title': 'Basic Wound Care',
                'content': 'Clean minor cuts with water, apply antiseptic, and cover with a sterile bandage. Seek medical help for deep wounds.',
                'category': 'First Aid'
            },
            {
                'title': 'CPR Basics',
                'content': 'Learn basic CPR techniques: Call emergency services, check responsiveness, perform chest compressions at 100-120 per minute.',
                'category': 'First Aid'
            },
            {
                'title': 'Prevent Cold and Flu',
                'content': 'During cold season, avoid crowded places, wear masks, and boost immunity with vitamin C rich foods.',
                'category': 'Seasonal Diseases'
            },
            {
                'title': 'Monsoon Health Precautions',
                'content': 'During monsoon, drink boiled water, avoid street food, and keep surroundings clean to prevent waterborne diseases.',
                'category': 'Seasonal Diseases'
            },
            {
                'title': 'Exercise Regularly',
                'content': 'Engage in at least 30 minutes of physical activity daily. This can include walking, jogging, or any sport you enjoy.',
                'category': 'Nutrition'
            },
            {
                'title': 'Limit Screen Time',
                'content': 'Reduce screen time, especially before bedtime. Take regular breaks from computers and phones to rest your eyes.',
                'category': 'Mental Health'
            },
            {
                'title': 'Maintain Good Posture',
                'content': 'Sit and stand with proper posture to prevent back pain and improve overall health. Keep your shoulders back and spine straight.',
                'category': 'Mental Health'
            }
        ]

        for tip_data in tips_data:
            tip, created = Tip.objects.get_or_create(
                title=tip_data['title'],
                defaults={
                    'content': tip_data['content'],
                    'category': categories[tip_data['category']]
                }
            )
            if created:
                self.stdout.write(f'Created tip: {tip.title}')

        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully created {Category.objects.count()} categories and {Tip.objects.count()} tips'
            )
        )
