from django.urls import path
from .views import ProfileDetailView,ProfileUpdateView,UserWithProfileCreateView,UserBugStatsListView
from django.contrib.auth.views import PasswordChangeView,PasswordChangeDoneView
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('profile/',ProfileDetailView.as_view(),name='profile-detail'),
    path('user-stats/', UserBugStatsListView.as_view(), name='user_stats'),
    path('create-user/', UserWithProfileCreateView.as_view(), name='user_create'),
    path('profile/edit',ProfileUpdateView.as_view(),name='profile-edit'),
    path('password/change/',PasswordChangeView.as_view(template_name='accounts/password_change.html'),name='password-change'),
    path('passwod/change/done/',PasswordChangeDoneView.as_view(template_name='accounts/password_change_done.html'),name='password_change_done'),
    path('password/reset/',auth_views.PasswordResetView.as_view(template_name='accounts/password_reset.html'),name='password-reset'),
    path('password/reset/done/',auth_views.PasswordResetDoneView.as_view(template_name='accounts/password_reset_done.html'),name='password_reset_done'),
    path('password/reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(template_name='accounts/password_reset_confirm.html'), name='password_reset_confirm'),
    path('password/reset/complete/', auth_views.PasswordResetCompleteView.as_view(template_name='accounts/password_reset_complete.html'), name='password_reset_complete'),
]
