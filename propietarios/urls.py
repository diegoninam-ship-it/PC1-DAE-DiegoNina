from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_propietarios, name='lista_propietarios'),
    path('nuevo/', views.crear_propietario, name='crear_propietario'),
    path('editar/<int:id>/', views.editar_propietario, name='editar_propietario'),
    path('eliminar/<int:id>/', views.eliminar_propietario, name='eliminar_propietario'),
]