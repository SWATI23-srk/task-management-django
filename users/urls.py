# old
from django.urls import path
from .views import home, RegisterView, CustomLoginView, CustomLogoutView


urlpatterns = [
    path('', home, name='home'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('register/', RegisterView.as_view(), name='register'),
    path('logout/', CustomLogoutView.as_view(), name='logout'),

    
]



# from django.contrib.auth import views as auth_views
# from yourapp import views

# urlpatterns = [
#     path('', views.home, name='home'),  # this is the protected home
#     path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
#     path('logout/', auth_views.LogoutView.as_view(), name='logout'),
#     path('register/', views.register, name='register'),  # if you have a custom register view
# ]
