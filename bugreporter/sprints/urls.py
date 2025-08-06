from django.urls import path
from . views import SprintListView,SprintCreateView,SprintDetailView,SprintUpdateView

urlpatterns = [
    path('',SprintListView.as_view(),name='sprint_list'),
    path('create',SprintCreateView.as_view(),name='sprint_create'),
    path('detail/<int:pk>',SprintDetailView.as_view(),name='sprint_detail'),
    path('update/<int:pk>',SprintUpdateView.as_view(),name='sprint_update'),
]
