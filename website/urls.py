from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('courses/', views.courses, name='courses'),
    path('contact/', views.contact, name='contact'),

    path('login/', views.login_page, name='login'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('logout/', views.logout_page, name='logout'),
    path('admin-courses/', views.course_list, name='manage_courses'),

path('admin-courses/add/', views.add_course, name='add_course'),

path('admin-courses/edit/<int:course_id>/', views.edit_course, name='edit_course'),

path('admin-courses/delete/<int:course_id>/', views.delete_course, name='delete_course'),
]