from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from . import views

urlpatterns = [
    path('register/',     views.register,      name='register'),
    path('login/',        LoginView.as_view(template_name='Academy/login.html'), name='login'),
    path('logout/',       LogoutView.as_view(), name='logout'),
    path('dashboard/',    views.dashboard,     name='dashboard'),
    path('worker/',       views.worker_page,   name='worker'),
    path('admin-panel/',  views.admin_panel,   name='admin_panel'),
]