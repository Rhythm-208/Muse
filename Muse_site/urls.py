from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name='home'),
    path('upload/',views.upload,name='upload'),
    path('<int:muse_id>/score/',views.score,name='score'),
    path('prev/',views.prev,name='prev'),
    path('register/', views.register, name='register'),

]