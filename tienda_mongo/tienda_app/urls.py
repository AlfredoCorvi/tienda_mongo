from django.urls import path
from . import views

urlpatterns = [
    path('', views.producto_lista, name='lista'),
    
    # 1. Mueve la ruta de creación ARRIBA de las dinámicas 🚀
    path('producto/nuevo/', views.producto_crear, name='crear'),
    
    # 2. Las rutas con <str:pk> van abajo para que no "absorban" a 'nuevo/'
    path('producto/<str:pk>/', views.producto_detalle, name='detalle'),   
    path('producto/<str:pk>/editar/', views.producto_editar, name='editar'),    
    path('producto/<str:pk>/eliminar/', views.producto_eliminar, name='eliminar'),  
]