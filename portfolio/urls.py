from django.urls import path
from . import views

urlpatterns = [
    # Public & Auth Routes
    path('', views.home, name='home'),
    path('login/', views.admin_login, name='admin_login'),
    path('logout/', views.admin_logout, name='admin_logout'),
    path('dashboard/', views.dashboard, name='dashboard'),

    # Data Management Routes (All handled via POST forms now)
    path('manage-profile/', views.manage_profile, name='manage_profile'),
    path('manage-project/', views.manage_project, name='manage_project'),
    path('manage-experience/', views.manage_experience, name='manage_experience'),
    path('manage-certificate/', views.manage_certificate, name='manage_certificate'),
    path('manage-blog/', views.manage_blog, name='manage_blog'),
    
    # New Skill Route!
    path('manage-skill/', views.manage_skill, name='manage_skill'), 
    # Add this under your Public & Auth Routes
    path('submit-contact/', views.submit_contact, name='submit_contact'),
]