from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from .models import Category, Tip


class CategoryModelTest(TestCase):
    def setUp(self):
        self.category = Category.objects.create(
            name="Nutrition",
            description="Tips about healthy eating",
            icon="nutrition"
        )

    def test_category_creation(self):
        self.assertEqual(self.category.name, "Nutrition")
        self.assertEqual(str(self.category), "Nutrition")


class TipModelTest(TestCase):
    def setUp(self):
        self.category = Category.objects.create(
            name="Nutrition",
            description="Tips about healthy eating"
        )
        self.tip = Tip.objects.create(
            title="Drink Water",
            content="Drink at least 8 glasses of water daily for better health.",
            category=self.category
        )

    def test_tip_creation(self):
        self.assertEqual(self.tip.title, "Drink Water")
        self.assertEqual(str(self.tip), "Drink Water")
        self.assertTrue(self.tip.is_active)


class TipAPITest(APITestCase):
    def setUp(self):
        self.category = Category.objects.create(
            name="Nutrition",
            description="Tips about healthy eating"
        )
        self.tip = Tip.objects.create(
            title="Drink Water",
            content="Drink at least 8 glasses of water daily for better health.",
            category=self.category
        )

    def test_get_tips_list(self):
        url = reverse('tip-list-create')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)

    def test_create_tip(self):
        url = reverse('tip-list-create')
        data = {
            'title': 'Exercise Daily',
            'content': 'Regular exercise improves your overall health and wellbeing.',
            'category': self.category.id
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Tip.objects.count(), 2)

    def test_get_tip_detail(self):
        url = reverse('tip-detail', kwargs={'pk': self.tip.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], 'Drink Water')

    def test_delete_tip(self):
        url = reverse('tip-detail', kwargs={'pk': self.tip.pk})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Tip.objects.count(), 0)
