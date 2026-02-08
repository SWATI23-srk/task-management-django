
from django.urls import path
from . import views
from .views import TaskListView , TaskCreateView, TaskUpdateView, TaskMarkCompleteView, TaskDeleteView, GroupListView, GroupCreateView, GroupDetailView, GroupMembersManageView, GroupEditView, GroupDeleteView
from .views import  HomeView

urlpatterns = [ 
    path('home/', HomeView.as_view(), name='home'),

    # path('', HomeView.as_view(), name='home'),   
    path('tasks/', TaskListView.as_view(), name='task_list'),
    path('create/', TaskCreateView.as_view(), name='task_create'), 
    path('create/for_group/<uuid:group_id>/', TaskCreateView.as_view(), name='task_create_for_group'),
    path('<uuid:pk>/update/', TaskUpdateView.as_view(), name='task_update'),
    path('<uuid:pk>/complete/', TaskMarkCompleteView.as_view(), name='task_complete'),
    path('<uuid:pk>/delete/', TaskDeleteView.as_view(), name='task_delete'),
    
    # #groups urls
    # path('groups/', GroupListView.as_view(), name='group_list'),
    # path('groups/create/', GroupCreateView.as_view(), name='group_create'),
    # path('groups/<uuid:pk>/', GroupDetailView.as_view(), name='group_detail'),  # 🟢 Add this line
    # path('groups/<uuid:pk>/members/', GroupMembersManageView.as_view(), name='group_members_manage'),
    # path('groups/<uuid:pk>/members/', views.GroupMembersManageView.as_view(), name='group_manage_members'),
    # path('groups/<uuid:pk>/edit/', GroupEditView.as_view(), name='group_edit'),
    # path('groups/<uuid:pk>/delete/', GroupDeleteView.as_view(), name='group_delete'),





    path('groups/', views.GroupListView.as_view(), name='group_list'),
    path('groups/create/', views.GroupCreateView.as_view(), name='group_create'),
    path('groups/<uuid:pk>/', views.GroupDetailView.as_view(), name='group_detail'),
    path('groups/<uuid:pk>/members/', views.GroupMembersManageView.as_view(), name='group_manage_members'),  # ✅ keep only this
    path('groups/<uuid:pk>/edit/', views.GroupEditView.as_view(), name='group_edit'),
    path('groups/<uuid:pk>/delete/', views.GroupDeleteView.as_view(), name='group_delete'),



]