from django.urls import path, include
from . import views

urlpatterns = [
    path("", views.home, name="Home"),
    path("manage-products/", views.add, name="Add"),
    path("add-wii/", views.pluswii, name="Add Wii"),
    path("delete-wii/", views.delwii, name="Delete Wii"),
    path("cvp-calc/", views.cvp_cal, name="Calculator"),
    path("file-manager-index/", views.filemanageindex, name="File Manager"),
    path("manage-products/information/", views.information, name="Information"),
    path("manage-products/information/add-info", views.info_plus, name="Add Info"),
    path("manage-products/information/del-info", views.info_delete, name="Delete Info"),
    path("file-manager-index/games/wii/", views.displaywiigames, name="Display Wii"),
    path("file-manager-index/games/gamecube/", views.displaygamecubegames, name="Display GameCube"),
    path("file-manager-index/games/gameboy-original/", views.displaygameboyO, name="Display Game Boy"),
    path("file-manager-index/games/gameboy-advance/", views.displaygameboyA, name="Display Game Boy Advance"),
    path("file-manager-index/games/gameboy-color/", views.displaygameboyC, name="Display Game Boy Color"),
    path("file-manager-index/games/supernintendo-es/", views.displaysnes, name="Display SNES"),
    path("file-manager-index/games/atari-2600/", views.displayatari, name="Display Atari")
]
