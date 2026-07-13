from django import forms 
from .models import Submission, Hacker, Vulnerability 
 
class SubmissionForm(forms.ModelForm): 
    class Meta: 
        model = Submission 
        fields = ['title', 'description', 'steps_to_reproduce', 'impact', 'vulnerability'] 
        widgets = { 
            'title': forms.TextInput(attrs={'class': 'form-control'}), 
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}), 
            'steps_to_reproduce': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}), 
            'impact': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}), 
            'vulnerability': forms.Select(attrs={'class': 'form-control'}), 
        } 
 
    def __init__(self, *args, **kwargs): 
        super().__init__(*args, **kwargs) 
        self.fields['vulnerability'].queryset = Vulnerability.objects.all() 
