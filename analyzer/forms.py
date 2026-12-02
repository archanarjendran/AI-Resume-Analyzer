
from django import forms
from .models import Resume

class ResumeForm(forms.ModelForm):

    class Meta:
        model = Resume
        fields = ['name', 'email', 'resume_file']

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your full name'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your email address'
            }),
            'resume_file': forms.ClearableFileInput(attrs={
                'class': 'form-control',
                'accept': '.pdf'
            }),
        }

    def clean_resume_file(self):
        file = self.cleaned_data.get('resume_file')
        

        if file and not file.name.lower().endswith('.pdf'):
            raise forms.ValidationError("Please upload a PDF file.")

        return file
