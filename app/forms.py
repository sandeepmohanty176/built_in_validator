from django import forms
from app.models import *

class TopicModelFrom(forms.ModelForm):
    reenteremail=forms.EmailField()
    class Meta():
        model= Topic
        fields='__all__'

    def clean(self):
        e=self.cleaned_data['email']
        re=self.cleaned_data['reenteremail']
        if e!=re:
            raise ValidationError('not matched')
        
