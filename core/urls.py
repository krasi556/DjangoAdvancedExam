from django.urls import path

from core import views

app_name = 'core'
urlpatterns = [
    path('', views.LoadMainPageView.as_view(), name='load-main-page'),
    path('redirect-home/', views.RedirectToMainPage.as_view(), name='redirect-home'),
    path('about-us/', views.LoadAboutUsPage.as_view(), name='about-us'),
    path('contact-us/', views.ContactUs.as_view(), name='contact-us')
]
