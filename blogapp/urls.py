from django.urls import path
from . import views

urlpatterns = [
    path('', views.post_list, name='post_list'),
    path('create/', views.post_create, name='post_create'),
    path('edit/<int:id>/', views.post_update, name='post_update'),
    path('delete/<int:id>/', views.post_delete, name='post_delete'),
    path('comment/<int:id>/', views.add_comment, name='add_comment'),
    path('comment/delete/<int:id>/', views.delete_comment, name='delete_comment'),
]
