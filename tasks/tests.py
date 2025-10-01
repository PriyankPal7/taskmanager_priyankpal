from django.test import TestCase

# Create your tests here.
from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from .models import Task

class TaskAPITest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='testuser', password='testpass')
        self.client.force_authenticate(user=self.user)
        self.task = Task.objects.create(title='Test Task', description='A test', owner=self.user)

    def test_get_tasks(self):
        response = self.client.get('/api/tasks/')
        self.assertEqual(response.status_code, 200)

    def test_create_task(self):
        data = {'title': 'New Task', 'description': 'Description'}
        response = self.client.post('/api/tasks/', data)
        self.assertEqual(response.status_code, 201)

    def test_update_task(self):
        response = self.client.put(f'/api/tasks/{self.task.id}/', {
            'title': 'Updated',
            'description': 'Updated desc',
            'completed': True
        })
        self.assertEqual(response.status_code, 200)

    def test_delete_task(self):
        response = self.client.delete(f'/api/tasks/{self.task.id}/')
        self.assertEqual(response.status_code, 204)
