"""
URL configuration for task_management project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
#IMP
# from tasks.api_views import TaskListAPI
# from django.contrib import admin
# from django.urls import path, include
# from rest_framework_simplejwt.views import (
#     TokenObtainPairView,
#     TokenRefreshView,
# )

# urlpatterns = [
#     path('admin/', admin.site.urls),

#     # ✅ JWT Auth endpoints
#     path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
#     path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

#     # ✅ include your app routes
#     path('api/', include('tasks.api_urls')),  # your task APIs
#     path('', include('tasks.urls')),  # web-based views
#     path('', include('users.urls')),
      
# ]

# old

# print("✅ USING MAIN URLS FILE")


# from django.contrib import admin
# from django.urls import path, include
# from users import views as user_views

# from django.contrib.auth import views as auth_views
# from users.views import CustomLoginView, CustomLogoutView, RegisterView

# from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView


# urlpatterns = [
#     path('admin/', admin.site.urls),

#     # Login, logout, register
#     path('login/', CustomLoginView.as_view(), name='login'),
#     path('logout/', CustomLogoutView.as_view(), name='logout'),
#     path('register/', RegisterView.as_view(), name='register'),

#     # ✅ Forgot password (password reset flow)
#     path('password-reset/', auth_views.PasswordResetView.as_view(template_name='users/password_reset.html'), name='password_reset'),
#     path('password-reset/done/', auth_views.PasswordResetDoneView.as_view(template_name='users/password_reset_done.html'), name='password_reset_done'),
#     path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(template_name='users/password_reset_confirm.html'), name='password_reset_confirm'),
#     path('reset/done/', auth_views.PasswordResetCompleteView.as_view(template_name='users/password_reset_complete.html'), name='password_reset_complete'),

#     # ✅ JWT Auth endpoints
#     path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
#     path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),


#     # Main pages
#     # path('', CustomLoginView.as_view()),
    
#     path('', include('users.urls')),

#     # path('users/', include('users.urls')),
#     path('tasks/', include('tasks.urls')),
#     path('api/', include('tasks.api_urls')),


#     # path('', CustomLoginView.as_view(), name='home'),
# ]

# new

from django.contrib import admin
from django.urls import path, include
from users import views as user_views

from django.contrib.auth import views as auth_views
from users.views import CustomLoginView, CustomLogoutView, RegisterView

from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from users.views import home  


urlpatterns = [
    path('', include('users.urls')),  # HOME MUST COME FIRST

    path('', home, name='home'),  

    path('admin/', admin.site.urls),

    # Auth
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', CustomLogoutView.as_view(), name='logout'),
    path('register/', RegisterView.as_view(), name='register'),

    # Password Reset
    path('password-reset/', auth_views.PasswordResetView.as_view(template_name='users/password_reset.html'), name='password_reset'),
    path('password-reset/done/', auth_views.PasswordResetDoneView.as_view(template_name='users/password_reset_done.html'), name='password_reset_done'),
    path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(template_name='users/password_reset_confirm.html'), name='password_reset_confirm'),
    path('reset/done/', auth_views.PasswordResetCompleteView.as_view(template_name='users/password_reset_complete.html'), name='password_reset_complete'),

    # Tasks
    path('tasks/', include('tasks.urls')),
    path('api/', include('tasks.api_urls')),
]



