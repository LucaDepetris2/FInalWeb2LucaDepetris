from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('sitio.urls')),
    path('cuentas/', include('cuentas.urls')),
    path('panel/', include('panel.urls')),
]
