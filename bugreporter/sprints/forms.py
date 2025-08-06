from django import forms
from .models import Sprint

class SprintForm(forms.ModelForm):
    class Meta:
        model=Sprint
        fields=['name','start_date','end_date','lead_developer','developers']
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date'}),
            'end_date': forms.DateInput(attrs={'type': 'date'}),
    }
    def clean(self):
        cleaned_data=super().clean()
        lead=cleaned_data.get('lead_developer')
        devs=cleaned_data.get('developers')
        
        if lead and devs and lead in devs:
            raise forms.ValidationError("Lead developer canot be one of the developers")
        return cleaned_data