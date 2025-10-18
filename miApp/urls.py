from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('categoria/<int:categoria_id>/', views.categoria, name='categoria'),
    path('producto/<int:producto_id>/', views.detalle_producto, name='detalle_producto'),
    path('buscar/', views.buscar, name='buscar'),  # ← ESTA LÍNEA ES CLAVE
]