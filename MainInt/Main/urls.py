"""
URL configuration for MainInt project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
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
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include("WiiSNapp.urls")),
    path('manage-products/', include("WiiSNapp.urls")),
    path('add-wii/', include("WiiSNapp.urls")),
    path('delete-wii/', include("WiiSNapp.urls")),
    path('cvp-calc/', include("WiiSNapp.urls")),
    path('file-manager-index/', include("WiiSNapp.urls")),
    path('manage-products/information/', include("WiiSNapp.urls")),
    path('manage-products/information/add-info', include("WiiSNapp.urls")),
    path("manage-products/information/del-info", include("WiiSNapp.urls")),
    path("file-manager-index/games/wii/", include("WiiSNapp.urls")),
    path("file-manager-index/games/gamecube/", include("WiiSNapp.urls")),
    path("file-manager-index/games/gameboy-original/", include("WiiSNapp.urls")),
    path("file-manager-index/games/gameboy-advance/", include("WiiSNapp.urls")),
    path("file-manager-index/games/gameboy-color/", include("WiiSNapp.urls")),
    path("file-manager-index/games/supernintendo-es/", include("WiiSNapp.urls")),
    path("file-manager-index/games/atari-2600/", include("WiiSNapp.urls"))
]
