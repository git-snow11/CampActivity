from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('activites/', views.liste_activites, name='liste_activites'),
    path('planning/', views.planning, name='planning'),
    
]