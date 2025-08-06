from django.db import models
from django.core.validators import RegexValidator
from django.contrib.auth.models import User
from datetime import timedelta
from django.utils import timezone
from sprints.models import Sprint
# model for bug

class Bug(models.Model):
    bug_id=models.CharField(max_length=10,unique=True,null=True,blank=True)
    STATUS_CHOICES = [
        ('open','Open'),
        ('in_progress','In Progress'),
        ('fixed','Fixed'),
        ('closed','Closed')
        
    ]
    
    PLATFORM_CHOICES=[
        ('windows','Windows'),
        ('web','Web'),
        ('ios','Ios')
    ]
    info = models.CharField(max_length=255)
    screenshot = models.ImageField(upload_to='screenshots/',blank=True,null=True)
    created_by=models.ForeignKey(User,related_name='bugs_created',on_delete=models.CASCADE)
    fixed_by=models.ForeignKey(User,related_name='bugs_fixed',on_delete=models.SET_NULL,null=True,blank=True)
    contact_number=models.CharField(
        max_length=10,
        validators=[
            RegexValidator(
                regex=r'^[6-9]\d{9}$',
                message='Enter a 10 digit phone number!'
            )
        ]
    )
    status=models.CharField(max_length=20,choices=STATUS_CHOICES,default='open')
    created_at=models.DateTimeField(auto_now_add=True)
    # updated_at=models.DateTimeField(auto_now=True)
    updated_at=models.DateTimeField(blank=True,null=True)
    sprint=models.ForeignKey(Sprint,on_delete=models.CASCADE, related_name='bugs')
    platform = models.CharField(max_length=10, choices=PLATFORM_CHOICES, default='web')
    
    def __str__(self):
        return f"{self.info[:50]}..."
    
    def save(self,*args,**kwargs):
        if self.status!='closed':
            self.updated_at=timezone.now()
        if not self.bug_id:
            last=Bug.objects.all().order_by('-id').first()
            next_id= 1 if not last or not last.bug_id else int(last.bug_id[3:])+1
            self.bug_id=f"BUG{next_id:03d}"
        super().save(*args,**kwargs)
        
    #time calculation
    def get_bug_duration(self):
        if self.status and self.updated_at:
            duration=self.updated_at-self.created_at
            total_seconds = int(duration.total_seconds())
            hours, remainder = divmod(total_seconds, 3600)
            minutes, seconds = divmod(remainder, 60)
            return f"{hours}h {minutes}m {seconds}s"
        return None
