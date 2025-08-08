from django.shortcuts import render, redirect, get_object_or_404
from .models import Job
from django.http import HttpResponse

saved_jobs_list = []

def recommended_jobs(request):
    jobs = Job.objects.all()
    return render(request, 'recommended.html', {'jobs': jobs})

def save_job(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    if job not in saved_jobs_list:
        saved_jobs_list.append(job)
    return HttpResponse("Job saved successfully!")

def remove_job(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    if job in saved_jobs_list:
        saved_jobs_list.remove(job)
    return redirect('saved_jobs')

def saved_jobs(request):
    return render(request, 'saved_jobs.html', {'jobs': saved_jobs_list})

def personalized_jobs(request):
    if request.method == 'POST':
        skill = request.POST.get('skill')
        location = request.POST.get('location')
        description = request.POST.get('description')

        jobs = Job.objects.filter(
            skills__icontains=skill,
            location__icontains=location,
            description__icontains=description
        )
        return render(request, 'personalized_jobs.html', {'jobs': jobs})
    return render(request, 'personalized_jobs.html')

def job_alert_form(request):
    return render(request, 'job_alert_form.html')

def job_alert_results(request):
    skill = request.GET.get('skill', '')
    location = request.GET.get('location', '')
    jobs = Job.objects.filter(
        skills__icontains=skill,
        location__icontains=location
    )
    return render(request, 'job_alert_results.html', {'jobs': jobs})

# Add this import at the top if not present
from django.db.models import Q

# Final fixed view function
def personalized_jobs(request):
    jobs = []
    if request.method == 'GET':
        skills = request.GET.get('skills', '')
        location = request.GET.get('location', '')

        if skills or location:
            skill_list = [skill.strip().lower() for skill in skills.split(',') if skill.strip()]
            location = location.strip().lower()

            jobs = Job.objects.all()

            if skill_list:
                skill_queries = Q()
                for skill in skill_list:
                    skill_queries |= Q(skills__icontains=skill)
                jobs = jobs.filter(skill_queries)

            if location:
                jobs = jobs.filter(location__icontains=location)

    return render(request, 'personalized_jobs.html', {'jobs': jobs})