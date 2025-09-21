from django import forms
from .models import Notification



class NoteForm(forms.Form):

    class Meta:
        model = Notification
        fields = ['title', 'message', 'start_time']

    title = forms.CharField(widget=forms.TextInput(attrs={
        'placeholder': f"title of your plan".title()
    }))    
    message = forms.CharField(widget=forms.TextInput(attrs={
        'placeholder': f"detail of your plan".title()
    }))

    start_time = forms.DateField(widget=forms.DateInput(attrs={
        'placeholder': 'Start date',
        'type': 'date'
    }))
