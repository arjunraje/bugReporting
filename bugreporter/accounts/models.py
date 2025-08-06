from django.db import models
from django.contrib.auth.models import User
from django.core.validators import RegexValidator
# Create your models here.

class UserProfile(models.Model):
    ROLE_CHOICE=(
        ('developer','Developer'),
        ('tester','Tester'),
    )
    user=models.OneToOneField(User,on_delete=models.CASCADE)
    address=models.TextField(blank=True,null=True)
    contact_number=models.CharField(
        max_length=10,
        validators=[
            RegexValidator(
                regex=r'^[6-9]\d{9}$',
                message='Enter a 10 digit phone number!'
            )
        ]
    )
    role=models.CharField(max_length=10,choices=ROLE_CHOICE)
    
    def __str__(self):
        return self.user.username