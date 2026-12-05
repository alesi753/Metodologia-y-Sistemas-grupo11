# Enrutador principal del servidor
"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.conf import (
    settings,
)  # permite acceder a la configuración del proyecto Django, incluyendo variables como DEBUG, MEDIA_URL, MEDIA_ROOT, etc.
from django.conf.urls.static import (
    static,
)  # cuando estas en modo debug, sirve los archivos subidos (programas, material, prácticas) desde el servidor de desarrollo de Django. En producción, esto lo hace el servidor web (como Nginx o Apache) y no Django.
from django.contrib import (
    admin,
)  # permite acceder a la interfaz de administración de Django, donde se pueden gestionar los modelos y datos de la aplicación.
from django.urls import include, path

urlpatterns = [  # es una lista de patrones de URL y las vistas que corresponden a esos patrones.
    path("admin/", admin.site.urls),
    path("accounts/", include("django.contrib.auth.urls")),
    path("", include("aula.urls")),
]

# En desarrollo Django sirve los archivos subidos (programas, material, prácticas).
# En producción eso lo hace el servidor web.
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
