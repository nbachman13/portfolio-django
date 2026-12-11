from django.shortcuts import render, get_object_or_404

from .models import Project, Skill


def index(request):
    """The home page, showing up to 3 featured projects."""
    featured_projects = Project.objects.all()[:3]
    context = {'featured_projects': featured_projects}
    return render(request, 'portfolio/index.html', context)


def about(request):
    """The About page."""
    return render(request, 'portfolio/about.html')


def projects(request):
    """Show all projects."""
    project_list = Project.objects.all()
    context = {'projects': project_list}
    return render(request, 'portfolio/projects.html', context)


def project_detail(request, slug):
    """Show a single project and all its details."""
    project = get_object_or_404(Project, slug=slug)
    context = {'project': project}
    return render(request, 'portfolio/project_detail.html', context)


def skills(request):
    """Show all skills, grouped by category."""
    skill_list = Skill.objects.all()
    context = {'skills': skill_list}
    return render(request, 'portfolio/skills.html', context)


def resume(request):
    """The Resume page."""
    return render(request, 'portfolio/resume.html')


def contact(request):
    """The Contact page. The form gets added in Step 5."""
    return render(request, 'portfolio/contact.html')