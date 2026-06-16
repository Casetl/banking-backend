from django.urls import path
from .views import MeView, ProfileView

urlpatterns = [
    path('me/', MeView.as_view(), name='me'),
    path('me/profile/', ProfileView.as_view(), name='profile'),
]
