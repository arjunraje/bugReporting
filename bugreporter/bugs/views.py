from django.contrib import messages
from django.shortcuts import redirect, render
from django.views.generic import ListView,DetailView,CreateView,UpdateView,TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin,UserPassesTestMixin
from django.urls import reverse_lazy
import openpyxl.workbook
from . models import Bug    
import openpyxl
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from . forms import ExcelUploadForm
import pandas as pd
from .mixins import TesterRequiredMixin
from datetime import timedelta

# view for home page
class HomeView(TemplateView):
    template_name='bugs/home.html'

# View lsit bugs
class BugListView(ListView):
    model=Bug
    template_name='bugs/bug_list.html'
    context_object_name='bugs'
    
# view for Details of bug
class BugDetailView(LoginRequiredMixin,DetailView):
    model=Bug
    template_name='bugs/bug_detail.html'
    context_object_name='bug'
# view for bug creation
class BugCreateView(LoginRequiredMixin,CreateView):
    model=Bug
    fields=['info','screenshot','contact_number','status','sprint','platform']
    template_name='bugs/bug_form.html'
    success_url=reverse_lazy('bug_list')
    
    def form_valid(self, form):
        form.instance.created_by=self.request.user
        return super().form_valid(form)
    
# view for bug updation
class BugUpdateView(LoginRequiredMixin,TesterRequiredMixin,UpdateView):
    model=Bug
    fields=['info','screenshot','contact_number','status','fixed_by']
    template_name='bugs/bug_form.html'
    success_url=reverse_lazy('bug_list')
    
    def form_valid(self, form):
        if form.instance.status=='fixed':
            form.instance.fixed_by = self.request.user
        return super().form_valid(form)
    
# view for status updation
class BugStatusUpdateView(LoginRequiredMixin ,UpdateView):
    model=Bug
    fields=['status']
    template_name='bugs/bug_status_update.html'
    success_url=reverse_lazy('bug_list')
    
    def form_valid(self, form):
        if form.instance.status=='fixed':
            form.instance.fixed_by=self.request.user
        return super().form_valid(form)
    
# function for report download in exl forate
@login_required
def download_bug_report(request):
    wb=openpyxl.Workbook()
    ws=wb.active
    ws.title='Bug Report'
    
    headers=['Bug ID','Info','Status','Created By','Created At','Updated At','Fixed By']
    ws.append(headers)
    
    bugs=Bug.objects.all()
    for bug in bugs:
        ws.append([
            bug.bug_id,
            bug.info,
            bug.get_status_display(),
            bug.created_by.username,
            bug.created_at.strftime("%Y-%m-%d %H:%M"),
            bug.updated_at.strftime("%Y-%m-%d %H:%M"),
            bug.fixed_by.username if bug.fixed_by else ''
        ])
        
    response=HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition']='attachment; filename=bug_report.xlsx'
    wb.save(response)
    return response

# view for handling Excel Upload
@login_required
def upload_bug_status(request):
    if request.method == 'POST':
        form = ExcelUploadForm(request.POST, request.FILES)

        if form.is_valid():
            excel_file = request.FILES['file']

            # Validate file extension
            if not excel_file.name.endswith('.xlsx'):
                messages.error(request, 'Only .xlsx files are allowed.')
                return redirect('bug_status_upload')

            try:
                #  Read file into DataFrame
                df = pd.read_excel(excel_file)

                # Check for required columns
                required_columns = {'bug_id', 'status'}
                if not required_columns.issubset(df.columns):
                    messages.error(request, 'Excel must contain "bug_id" and "status" columns.')
                    return redirect('bug_status_upload')

                updated_count = 0
                not_found_ids = []

                for _, row in df.iterrows():
                    try:
                        bug = Bug.objects.get(bug_id=row['bug_id'])
                        bug.status = row['status']
                        if row['status']=='fixed':
                            bug.fixed_by=request.user
                        bug.save()
                        updated_count += 1
                    except Bug.DoesNotExist:
                        not_found_ids.append(row['bug_id'])

                msg = f"{updated_count} bug(s) updated successfully."
                if not_found_ids:
                    msg += f" Bug IDs not found: {', '.join(map(str, not_found_ids))}."
                messages.success(request, msg)
                return redirect('bug_list')

            except Exception as e:
                messages.error(request, f"Error reading file: {e}")
                return redirect('bug_status_upload')
    else:
        form = ExcelUploadForm()

    return render(request, 'bugs/upload_bug.html', {'form': form})




  