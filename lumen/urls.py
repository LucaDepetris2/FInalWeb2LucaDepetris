from django.contrib import admin
from django.urls import include, path

from sitio.views import ConsultasAPI

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('sitio.urls')),
    path('cuentas/', include('cuentas.urls')),
    path('panel/', include('panel.urls')),
    path('api/consultas/', ConsultasAPI.as_view(), name='api_consultas'),
]
