

from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='home'),

    path('register/', views.register_student, name='register_student'),
    path('students/', views.student_list, name='student_list'),
    path('edit/<int:id>/', views.edit_student, name='edit_student'),
    path('delete/<int:id>/', views.delete_student, name='delete_student'),
    path('search/', views.search_student, name='search_student'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('create-account/', views.register_user, name='register_user'),
]