from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import UserProfile

class UserWithProfileCreationForm(UserCreationForm):
    role=forms.ChoiceField(choices=UserProfile.ROLE_CHOICE,required=True)
    
    class Meta:
        model=User
        fields=['username','role']
        