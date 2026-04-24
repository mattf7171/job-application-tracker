from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('add/', views.add_application, name='add_application'),
    path('edit/<int:pk>/', views.edit_application, name='edit_application'),
    path('delete/<int:pk>/', views.delete_application, name='delete_application'),

    path('resumes/', views.resume_list, name='resume_list'),
    path('resumes/add/', views.add_resume, name='add_resume'),

    path('scrape/', views.scrape_job, name='scrape_job'),
]