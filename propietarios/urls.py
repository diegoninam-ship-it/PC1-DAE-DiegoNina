from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_propietarios, name='lista_propietarios'),
    path('nuevo/', views.crear_propietario, name='crear_propietario'),
]