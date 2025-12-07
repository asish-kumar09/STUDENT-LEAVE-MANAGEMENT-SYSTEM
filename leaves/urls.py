from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('',views.login_view,name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('logout/', views.logout_view, name='logout'),
    path('apply/', views.apply_view, name='apply'),
    path('history/', views.history_view, name='history'),
    path('student/', views.student_panel_view, name='student_panel'),
    path('teacher-panel/', views.teacher_panel_view, name='teacher_panel'),
    path('hod-panel/', views.hod_panel_view, name='hod_panel'),
    path('admin-panel/', views.admin_panel_view, name='admin_panel'),
]
