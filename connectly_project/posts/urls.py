from django.urls import path
from . import views

urlpatterns = [
    # Users
    path('users/create/', views.create_user, name='create_user'),
    path('users/read/', views.get_user, name='read_user'),
    # User CRUD
    path('users/update/<int:user_id>', views.update_user, name='update_user'),
    path('users/delete/<int:user_id>', views.delete_user, name='delete_user'),
    
    # path('users/update/<int:post_id>/', views.update_user, name='update_user'),
    # path('users/delete/<int:post_id>/', views.delete_user, name='delete_user'),
    
    # Posts
    path('posts/create/', views.create_post, name='create_post'),
    path('posts/read/', views.get_post, name='read_post'),
    # Post CRUD
    path('posts/<int:post_id>/update/', views.update_post, name='update_post'),
    path('posts/<int:post_id>/delete/', views.delete_post, name='delete_post'),

    
    # path('posts/update/<int:post_id>/', views.update_post, name='update_post'),
    # path('posts/delete/<int:post_id>/', views.delete_post, name='delete_post'),


]