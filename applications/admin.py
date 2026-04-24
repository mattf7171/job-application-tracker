from django.contrib import admin
from .models import JobApplication, ResumeVersion


admin.site.register(JobApplication)
admin.site.register(ResumeVersion)