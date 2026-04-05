from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_propiedades, name='lista_propiedades'),
    path('nuevo/', views.crear_propiedad, name='crear_propiedad'),
]