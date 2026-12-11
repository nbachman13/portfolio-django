"""Defines URL patterns for portfolio."""
from django.urls import path

from . import views

app_name = 'portfolio'
urlpatterns = [
    # Home page
    path('', views.index, name='index'),
    # About page
    path('about/', views.about, name='about'),
    # Page that shows all projects
    path('projects/', views.projects, name='projects'),
    # Detail page for a single project
    path('projects/<slug:slug>/', views.project_detail, name='project_detail'),
    # Skills page
    path('skills/', views.skills, name='skills'),
    # Resume page
    path('resume/', views.resume, name='resume'),
    # Contact page
    path('contact/', views.contact, name='contact'),
]