from django.shortcuts import render
from .models import Job

# Create your views here.
def job_list(request):
    query = request.GET.get("q")
    jobs = Job.objects.all()
    if query:
        jobs = jobs.filter(title__icontains=query)
    return render(request, 'jobs/job_list.html', {'jobs': jobs, 'query': query})