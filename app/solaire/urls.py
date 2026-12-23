from django.urls import path

from . import views

urlpatterns = [
    path("", views.accueil, name="accueil"),
    path("prevision/", views.prevision, name="prevision"),
    path("alertes/", views.alertes, name="alertes"),
    path("journees/", views.journees, name="journees"),
]
