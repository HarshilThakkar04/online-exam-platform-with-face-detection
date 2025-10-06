from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
from .views import CustomLoginView

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('register/', views.register, name='register'),
    path('test/', views.test_subject_select, name='test-subject-select'),
    path('test/<int:subject_id>/rules/', views.test_rules, name='test-rules'),
    path('test/<int:subject_id>/', views.take_test, name='take-test'),
    path('test/submit/', views.submit_test, name='submit-test'),
    path('exam-history/', views.exam_history, name='exam-history'),
    path('password_reset/', auth_views.PasswordResetView.as_view(template_name='studentapp/password_reset.html'), name='password_reset'),
    path('password_reset/done/', auth_views.PasswordResetDoneView.as_view(template_name='studentapp/password_reset_done.html'), name='password_reset_done'),
    path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(template_name='studentapp/password_reset_confirm.html'), name='password_reset_confirm'),
    path('reset/done/', auth_views.PasswordResetCompleteView.as_view(template_name='studentapp/password_reset_complete.html'), name='password_reset_complete'),
]