from django.urls import path

from . import views

urlpatterns = [
    # Dashboard - Gestor de Consultas
    path('', views.dashboard, name='dashboard'),
    path('consultas/nueva/', views.consulta_crear, name='consulta_crear'),
    path('consultas/<int:pk>/', views.consulta_detalle, name='consulta_detalle'),
    path('consultas/<int:pk>/editar/', views.consulta_editar, name='consulta_editar'),
    path('consultas/<int:pk>/eliminar/', views.consulta_eliminar, name='consulta_eliminar'),

    # CMS - Gestor de Contenidos (página Servicios)
    path('contenidos/', views.cms, name='cms'),
    path('contenidos/nuevo/', views.servicio_crear, name='servicio_crear'),
    path('contenidos/<int:pk>/editar/', views.servicio_editar, name='servicio_editar'),
    path('contenidos/<int:pk>/eliminar/', views.servicio_eliminar, name='servicio_eliminar'),
]
