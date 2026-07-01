from django.urls import path
from .views import save_gesture

urlpatterns = [
    path('save/', save_gesture),
]