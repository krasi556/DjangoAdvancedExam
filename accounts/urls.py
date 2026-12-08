from django.contrib.auth.views import PasswordResetView, PasswordResetDoneView, PasswordResetConfirmView, \
    PasswordResetCompleteView, PasswordChangeView, PasswordChangeDoneView
from django.urls import path, reverse_lazy

from accounts import views
from accounts.views import Logout

app_name = 'accounts'

urlpatterns = [
    path('register/', views.RegisterView.as_view(), name='register'),
    path('login/', views.Login.as_view(), name='login'),
    path('logout/', Logout.as_view(), name='logout'),
    path('profile/', views.ProfileView.as_view(), name='profile'),
    path('edit-profile/', views.EditProfileView.as_view(), name='edit-profile'),
    path('user-reviews/', views.UserReviews.as_view(), name='user-reviews'),
    path('delete-user/', views.DeleteUserProfile.as_view(), name='delete-user'),
    path('email-logs/', views.EmailLogsView.as_view(), name='email-logs'),

]
