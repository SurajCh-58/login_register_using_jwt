from django.urls import path
from . views import RegisterView,ProfileUpdateView,CustomTokenView
from rest_framework_simplejwt.views import TokenRefreshView,TokenBlacklistView
urlpatterns = [
    path('register/',RegisterView.as_view(),name="register"),
    path('profile/',ProfileUpdateView.as_view(),name="profile_update"),
    path('login/',CustomTokenView.as_view(),name="login"),
    path('refresh/',TokenRefreshView.as_view(),name="refresh"),
    path('logout/',TokenBlacklistView.as_view(),name="logout")
]
