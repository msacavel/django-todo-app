from django.urls import path
from todo import views

urlpatterns = [
    path('', views.index),
    path('create/', views.create),
    path('edit/<int:todo_id>/', views.edit),
    path('delete/<int:todo_id>/', views.delete),
    path('resolve/<int:todo_id>/', views.resolve),
]
