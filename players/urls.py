from django.urls import path
from . import views

urlpatterns = [
    path('create/', views.create_player, name='create_player'),
    path('details/', views.details_player, name='details_player'),
    path('edit/', views.edit_player, name='edit_player'),
    path('delete/', views.delete_player, name='delete_player'),
]