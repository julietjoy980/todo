

from django.urls import path
from . import views

urlpatterns = [
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    path('', views.todo_list, name='todo_list'),

    path('complete/<int:id>/', views.complete_task, name='complete_task'),
    path('edit/<int:id>/', views.edit_task, name='edit_task'),
    path('delete/<int:id>/', views.delete_task, name='delete_task'),
    path('details/<int:id>/', views.task_details, name='task_details'),  # ✅ THIS LINE
]
