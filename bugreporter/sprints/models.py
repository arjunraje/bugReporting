from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Sprint(models.Model):
    name=models.CharField(max_length=100)
    start_date=models.DateField()
    end_date=models.DateField()
    lead_developer=models.ForeignKey(User,on_delete=models.CASCADE,related_name='lead_sprints')
    developers=models.ManyToManyField(User,related_name='sprint_developers')
    
    def __str__(self):
        return self.name