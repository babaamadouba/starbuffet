

from django.urls import path
from . import views


urlpatterns = [
    path('login', views.login_user, name='login'),
    path('', views.liste_traiteurs, name='liste_traiteurs'),  
    path('inscrire/', views.inscrire_traiteur, name='inscrire_traiteur'),  
    path('inscrire_utilisateur/', views.inscrire, name='inscrire_utilisateur'),  
    path('traiteurs/<int:id>/detail/', views.detail_traiteur, name='detail_traiteur'),
    path('logout/', views.logout_user, name='logout'),
]

