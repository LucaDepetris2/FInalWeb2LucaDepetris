from django.urls import path

from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('portfolio/', views.portfolio, name='portfolio'),
    path('servicios/', views.servicios, name='servicios'),
    path('sobre-mi/', views.sobre_mi, name='sobre_mi'),
    path('contacto/', views.contacto, name='contacto'),
]
