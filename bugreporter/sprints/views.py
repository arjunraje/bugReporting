from django.shortcuts import render,redirect
from django.views.generic import ListView,CreateView,UpdateView,DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .models import Sprint
from bugs.models import Bug
from .forms import SprintForm
from datetime import timedelta
from django.db.models import Avg,F,ExpressionWrapper,DurationField,Sum
import pandas as pd
# view for list Sprint
class SprintListView(LoginRequiredMixin,ListView):
    model=Sprint
    template_name='sprints/sprint_list.html'
    context_object_name='sprints'

# view for creation
class  SprintCreateView(LoginRequiredMixin,CreateView):
    model=Sprint
    form_class=SprintForm
    template_name='sprints/sprint_form.html'
    success_url=reverse_lazy('sprint_list')

# view for detail view
class SprintDetailView(LoginRequiredMixin,DetailView):
    model=Sprint
    template_name='sprints/sprint_detail.html'
    context_object_name='sprint'
    
    
    def get_context_data(self, **kwargs):
        context=super().get_context_data(**kwargs)
        sprint=self.get_object()
        bugs=sprint.bugs.all()
        
        for bug in bugs:
            if bug.status!='open':
                bug.duration=bug.updated_at-bug.created_at
            else:
                bug.duration=timedelta()
        
        df=pd.DataFrame([
            {
            'platform':bug.platform,
            'developer':bug.fixed_by.username if bug.fixed_by else 'Unassigned',
            'duration':bug.updated_at-bug.created_at if bug.status!='open' else timedelta(0),
            }
            for bug in bugs
        ])
        
        if not df.empty:
            platform_avg=df.groupby('platform')['duration'].mean().reset_index()
            developer_avg=df.groupby('developer')['duration'].mean().reset_index()
            developer_total=df.groupby('developer')['duration'].sum().reset_index()
        else:
            platform_avg=developer_avg=developer_total=pd.DataFrame()
        
        context.update({
            'bugs':bugs,
            'platform_avg':platform_avg,
            'developer_avg':developer_avg,
            'developer_total':developer_total,
        })
        return context
#view for sprint updates

class SprintUpdateView(LoginRequiredMixin,UpdateView):
    model=Sprint
    form_class=SprintForm
    template_name='sprints/sprint_form.html'
    success_url=reverse_lazy('sprint_list')
    
# view for list user

