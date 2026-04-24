from django import forms
from .models import JobApplication, ResumeVersion


class JobApplicationForm(forms.ModelForm):
    class Meta:
        model = JobApplication
        fields = [
            'company_name',
            'job_title',
            'job_link',
            'location',
            'status',
            'date_applied',
            'resume_used',
            'notes',
        ]

        widgets = {
            'date_applied': forms.DateInput(attrs={'type': 'date'}),
            'notes': forms.Textarea(attrs={'rows': 4}),
        }


class ResumeVersionForm(forms.ModelForm):
    class Meta:
        model = ResumeVersion
        fields = ['name', 'description', 'file']

        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }