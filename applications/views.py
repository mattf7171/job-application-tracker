import requests
from bs4 import BeautifulSoup

from django.shortcuts import render, redirect, get_object_or_404
from .models import JobApplication, ResumeVersion
from .forms import JobApplicationForm, ResumeVersionForm


def dashboard(request):
    applications = JobApplication.objects.all().order_by('-created_at')

    total_count = applications.count()
    applied_count = applications.filter(status='Applied').count()
    interview_count = applications.filter(status='Interview').count()
    offer_count = applications.filter(status='Offer').count()
    rejected_count = applications.filter(status='Rejected').count()

    context = {
        'applications': applications,
        'total_count': total_count,
        'applied_count': applied_count,
        'interview_count': interview_count,
        'offer_count': offer_count,
        'rejected_count': rejected_count,
    }

    return render(request, 'applications/dashboard.html', context)


def add_application(request):
    if request.method == 'POST':
        form = JobApplicationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = JobApplicationForm()

    return render(request, 'applications/application_form.html', {
        'form': form,
        'title': 'Add Job Application'
    })


def edit_application(request, pk):
    application = get_object_or_404(JobApplication, pk=pk)

    if request.method == 'POST':
        form = JobApplicationForm(request.POST, instance=application)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = JobApplicationForm(instance=application)

    return render(request, 'applications/application_form.html', {
        'form': form,
        'title': 'Edit Job Application'
    })


def delete_application(request, pk):
    application = get_object_or_404(JobApplication, pk=pk)

    if request.method == 'POST':
        application.delete()
        return redirect('dashboard')

    return render(request, 'applications/application_confirm_delete.html', {
        'application': application
    })


def resume_list(request):
    resumes = ResumeVersion.objects.all().order_by('-created_at')
    return render(request, 'applications/resume_list.html', {
        'resumes': resumes
    })


def add_resume(request):
    if request.method == 'POST':
        form = ResumeVersionForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('resume_list')
    else:
        form = ResumeVersionForm()

    return render(request, 'applications/resume_form.html', {
        'form': form,
        'title': 'Add Resume Version'
    })


def scrape_job(request):
    scraped_data = None
    error = None

    if request.method == 'POST':
        url = request.POST.get('job_url')

        try:
            response = requests.get(url, timeout=5)
            soup = BeautifulSoup(response.text, 'html.parser')

            page_title = soup.title.string if soup.title else 'No title found'

            scraped_data = {
                'url': url,
                'page_title': page_title,
            }

        except Exception as e:
            error = f'Could not scrape the page: {e}'

    return render(request, 'applications/scrape_job.html', {
        'scraped_data': scraped_data,
        'error': error
    })