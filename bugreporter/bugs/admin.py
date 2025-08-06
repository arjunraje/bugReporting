from django.contrib import admin
from . models import Bug
# Register your models here.

class BugAdmin(admin.ModelAdmin):
    list_display = ('info','created_by','fixed_by','status','created_at','updated_at')
    fields = ['info', 'screenshot', 'created_by', 'fixed_by', 'contact_number', 'status']


    
admin.site.register(Bug,BugAdmin)