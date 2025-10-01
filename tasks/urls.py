from django.urls import path
from .views import TaskListCreate, TaskDetail, RegisterView

urlpatterns = [
    path('tasks/', TaskListCreate.as_view(), name='task-list-create'),
    path('tasks/<int:pk>/', TaskDetail.as_view(), name='task-detail'),
    path('register/', RegisterView.as_view(), name='register'),
]

# Register
# curl -X POST http://localhost:8000/api/register/ \
#   -H "Content-Type: application/json" \
#   -d '{"username": "newuser", "password": "newpassword"}'

# Login to get JWT token
# curl -X POST http://localhost:8000/api/token/ \
#   -H "Content-Type: application/json" \
#   -d '{"username": "newuser", "password": "newpassword"}'

# Create Task (replace <TOKEN> with actual token)
# curl -X POST http://localhost:8000/api/tasks/ \
#   -H "Authorization: Bearer <TOKEN>" \
#   -H "Content-Type: application/json" \
#   -d '{"title": "Sample Task", "description": "Do something"}'

