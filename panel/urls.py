from django.urls import path

from . import views

urlpatterns = [
    # Dashboard - Gestor de Consultas
    path('', views.dashboard, name='dashboard'),
    path('consultas/nueva/', views.consulta_crear, name='consulta_crear'),
    path('consultas/<int:pk>/', views.consulta_detalle, name='consulta_detalle'),
    path('consultas/<int:pk>/editar/', views.consulta_editar, name='consulta_editar'),
    path('consultas/<int:pk>/eliminar/', views.consulta_eliminar, name='consulta_eliminar'),
]
