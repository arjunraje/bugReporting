from django.shortcuts import render,get_object_or_404
from django.views.generic import DetailView,UpdateView,ListView,CreateView
from .models import UserProfile
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.models import User
from django.contrib.auth.decorators import user_passes_test
from django.utils.decorators import method_decorator
from . forms import UserWithProfileCreationForm
from django.contrib.auth.models import Group
from bugs.models import Bug
from django.db.models import Avg, ExpressionWrapper, F, DurationField
from django.contrib.auth.models import User


class UserBugStatsListView(LoginRequiredMixin,ListView):
    model=User
    template_name='accounts/user_bug_stats_list.html'
    context_object_name='users'
    
    def get_queryset(self):
        queryset= User.objects.all()
        
        for user in queryset:
            user.avg_bug_duration=Bug.objects.filter(
                fixed_by=user
            ).annotate(
                duration=ExpressionWrapper(
                    F('updated_at')-F('created_at'),
                    output_field=DurationField()
                )
            ).aggregate(avg_duration=Avg('duration'))['avg_duration']
        return queryset

class ProfileDetailView(LoginRequiredMixin,DetailView):
    model=UserProfile
    template_name='accounts/profile_detail.html'
    context_object_name='profile'
    
    def get_object(self):
        return get_object_or_404(UserProfile,user=self.request.user)
    
class ProfileUpdateView(LoginRequiredMixin ,UpdateView):
    model=UserProfile
    fields=['address','contact_number','role']
    template_name='accounts/profile_update.html'
    success_url=reverse_lazy('profile-detail')
    
    def get_object(self):
        return get_object_or_404(UserProfile,user=self.request.user)
    
        
@method_decorator(user_passes_test(lambda u: u.is_superuser), name='dispatch')
class UserWithProfileCreateView(CreateView):
    model = User
    form_class = UserWithProfileCreationForm
    template_name = 'accounts/create_user.html'
    success_url = reverse_lazy('bug_list')  # Or wherever you redirect

    def form_valid(self, form):
        print(form.cleaned_data)
        user = form.save()

        # Assign group based on role from form.cleaned_data
        role = form.cleaned_data.get('role')
        if role:
            group_name = role.capitalize()
            group, created = Group.objects.get_or_create(name=group_name)
            user.groups.add(group)

        return super().form_valid(form)

     