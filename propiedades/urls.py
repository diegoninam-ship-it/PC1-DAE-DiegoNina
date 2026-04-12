from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_propiedades, name='lista_propiedades'),
    path('nuevo/', views.crear_propiedad, name='crear_propiedad'),
    path('editar/<int:id>/', views.editar_propiedad, name='editar_propiedad'),
    path('eliminar/<int:id>/', views.eliminar_propiedad, name='eliminar_propiedad'),
]