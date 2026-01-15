from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('profile/', views.profile, name='profile'),
    path('lokasi/', views.lokasi, name='lokasi'),
    path('galeri/', views.galeri, name='galeri'),
    path('ppdb/', views.ppdb, name='ppdb'),
    path("hasil_ppdb/", views.hasil_ppdb, name='hasil_ppdb'),
]