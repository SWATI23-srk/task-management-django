
# from django.urls import path
# from .api_views import TaskListCreateAPIView, UserTaskListAPI

# urlpatterns = [
#     # path('tasks/', TaskListCreateAPIView.as_view(), name='task-list-create'),

#     path('tasks/', UserTaskListAPI.as_view(), name='api_task_list'),
# ]

# from django.urls import path
# from .api_views import TaskListAPI

# urlpatterns = [
#     path('tasks/', TaskListAPI.as_view(), name='api_task_list'),
# ]
from django.urls import path
from .api_views import TaskListAPIView

urlpatterns = [
    path('tasks/', TaskListAPIView.as_view(), name='api_task_list'),
]

