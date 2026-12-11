from django.contrib import messages
from django.shortcuts import render, get_object_or_404, redirect
from django.templatetags.static import static

from .forms import ContactForm
from .models import LearningTopic, Project, Skill


def cover_flow_items(projects):
    """Turn projects into the picture list the coverflow script expects:
    each cover image, its title, and a link to the project's page."""
    return [
        {
            'src': static(p.cover_image) if p.cover_image else '',
            'bg': '#fff',
            'alt': p.title,
            'href': p.get_absolute_url(),
        }
        for p in projects
    ]


def index(request):
    """The home page: a coverflow of the featured projects, in their set order."""
    featured_projects = Project.objects.filter(is_featured=True)
    context = {'flow_items': cover_flow_items(featured_projects)}
    return render(request, 'portfolio/index.html', context)


def about(request):
    """The About page."""
    return render(request, 'portfolio/about.html')


def projects(request):
    """Show all projects as a coverflow, in alphabetical order."""
    project_list = Project.objects.order_by('title')
    context = {'flow_items': cover_flow_items(project_list)}
    return render(request, 'portfolio/projects.html', context)


def project_detail(request, slug):
    """Show a single project and all its details."""
    project = get_object_or_404(Project, slug=slug)
    screenshots = list(project.screenshots.all())

    # Two or more screenshots become a coverflow, so the script needs their details.
    screenshot_items = [
        {'src': static(s.path), 'bg': s.background_color, 'alt': f'{project.title} screenshot {i}'}
        for i, s in enumerate(screenshots, start=1)
    ]

    # The "Next" link goes to the following project in Home order, wrapping around to the first.
    all_projects = list(Project.objects.all())
    next_project = all_projects[(all_projects.index(project) + 1) % len(all_projects)]

    context = {
        'project': project,
        'first_shot': screenshots[0] if screenshots else None,
        'screenshot_items': screenshot_items,
        'next_project': next_project,
        # How many of the four written sections are filled in. Four of them show as a 2 x 2 grid.
        'section_count': sum(bool(x) for x in (
            project.business_problem, project.role, project.challenges, project.lessons_learned)),
    }
    return render(request, 'portfolio/project_detail.html', context)


def skills(request):
    """Show all skills, grouped as AI & Automation, Programming & Web, Data & Analytics and Business & Operations."""
    skill_groups = []
    for code, label in Skill.GROUP_CHOICES:
        names = [s.name for s in Skill.objects.filter(group=code)]
        if names:
            skill_groups.append((label, names))
    learning = LearningTopic.objects.all()
    context = {'skill_groups': skill_groups, 'learning': learning}
    return render(request, 'portfolio/skills.html', context)


def resume(request):
    """The Resume page."""
    return render(request, 'portfolio/resume.html')


def contact(request):
    """The Contact page. Shows the form, and saves a message when it's sent."""
    if request.method == 'POST':
        form = ContactForm(data=request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thanks! I’ll get back to you soon.")
            # Redirect so refreshing the page doesn't send the message twice. The form comes back empty.
            return redirect('portfolio:contact')
    else:
        form = ContactForm()

    # Shows a blank form, or the filled-in form with errors under the fields that need fixing.
    return render(request, 'portfolio/contact.html', {'form': form})