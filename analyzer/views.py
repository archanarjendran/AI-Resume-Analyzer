
from django.shortcuts import render
from .forms import ResumeForm
from .utils import (
    extract_resume_text,
    extract_skills,
    match_job_skills
)


def upload_resume(request):
    if request.method == 'POST':
        form = ResumeForm(request.POST, request.FILES)
        job_description = request.POST.get('job_description', '')

        if form.is_valid() and job_description.strip():
            resume = form.save()

            extracted_text = extract_resume_text(
                resume.resume_file.path
            )

            skills = extract_skills(extracted_text)

            match_results = match_job_skills(
                skills,
                job_description
            )

            return render(request, 'analyzer/upload.html', {
                'form': ResumeForm(),
                'extracted_text': extracted_text,
                'skills': skills,
                'resume': resume,
                'job_description': job_description,
                **match_results
            })

    else:
        form = ResumeForm()
        job_description = ''

    return render(request, 'analyzer/upload.html', {
        'form': form,
        'job_description': job_description
    })
