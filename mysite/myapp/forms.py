from django import forms
from .models import Feedback

class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = '__all__'  # or list the fields explicitly, e.g. ['name', 'email', 'message']
