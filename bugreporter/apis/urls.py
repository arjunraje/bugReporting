from django.urls import path
from .views import DeveloperStatusApiView

urlpatterns = [
    path('developer-stats/',DeveloperStatusApiView.as_view(),name='developer-stats'),
]
