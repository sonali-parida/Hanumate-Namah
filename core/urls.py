
from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='home'),

    path('chalisa/', views.chalisa, name='chalisa'),

    path('naam-jap/', views.naam_jap, name='naam_jap'),

    path('katha/', views.katha, name='katha'),
]
