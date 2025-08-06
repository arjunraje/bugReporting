from django.urls import path
from .views import BugListView,BugCreateView,BugDetailView,BugUpdateView,HomeView,BugStatusUpdateView,download_bug_report,upload_bug_status
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import permission_required

decorated_bug_status_update = method_decorator(
    permission_required('bugs.change_bug', raise_exception=True),
    name='dispatch'
)(BugStatusUpdateView)


urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('bug/list',BugListView.as_view(),name='bug_list'),
    path('bug/<int:pk>',BugDetailView.as_view(),name='bug_detail'),
    path('bug/create',BugCreateView.as_view(),name='bug_create'),
    path('bug/<int:pk>/edit',BugUpdateView.as_view(),name='bug_update'),
    path('bug/<int:pk>/status',decorated_bug_status_update.as_view(),name='bug_status_update'),
    path('bug/download-report',download_bug_report,name='bug_download_report'),
    path('bug/upload-bugs',upload_bug_status,name='bug_status_upload'),
]
