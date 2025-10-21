from django.urls import path
from . import views

urlpatterns = [
    path('', views.games_list, name='games'),
    path('create/', views.create_game, name='create_game'),
    path('<int:pk>/details/', views.details_game, name='details_game'),
    path('<int:pk>/edit/', views.edit_game, name='edit_game'),
    path('<int:pk>/delete/', views.delete_game, name='delete_game'),
]