from rest_framework import serializers
from django.contrib.auth.models import User
from accounts.models import UserProfile
from bugs.models import Bug

class DeveloperStatusSerializers(serializers.ModelSerializer):
    contact_info=serializers.SerializerMethodField()
    bug_status=serializers.SerializerMethodField()
    
    class Meta:
        model=User
        fields=['id','username','contact_info','bug_status']
        
    def get_contact_info(self,obj):
        profile=getattr(obj,'profile',None)
        return{
            'pohne_no':profile.phone if profile and hasattr(profile, 'phone') else None
        }
        
    def get_bug_status(self,obj):
        bugs=Bug.objects.filter(fixed_by=obj)
        return{
            'pending': bugs.filter(status='open').count(),
            'in_progress': bugs.filter(status='in_progress').count(),
            'completed': bugs.filter(status__in=['fixed', 'closed']).count(),
            'total': bugs.count()
        }