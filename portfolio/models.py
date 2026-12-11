from django.db import models
from django.urls import reverse


class Project(models.Model):
    """A project shown on the portfolio."""
    CATEGORY_CHOICES = [
        ('chatbot', 'Chatbot'),
        ('automation', 'Agent Workflow / Automation'),
        ('agent', 'AI Agent'),
        ('media', 'Generative Media'),
        ('ml', 'Machine Learning'),
        ('web', 'Web Application'),
    ]

    # Basics shown on the project cover and at the top of the detail page
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, help_text="Used in the web address, e.g. /projects/job-agent/")
    tool = models.CharField(max_length=100, blank=True,
                            help_text='Short label shown on the cover, e.g. "n8n agents"')
    summary = models.CharField(max_length=300, help_text="One sentence")
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)

    # Detail page sections. Any section left blank is hidden on the page.
    business_problem = models.TextField(blank=True)
    description = models.TextField(blank=True)
    tools_used = models.CharField(max_length=300, help_text='Separate tools with " · " or commas')
    key_features = models.TextField(blank=True, help_text="One feature per line")
    role = models.TextField("My role", blank=True)
    challenges = models.TextField("Biggest challenge", blank=True)
    lessons_learned = models.TextField("What I learned", blank=True)

    # Visuals: paths inside the static folder, e.g. portfolio/img/cover-chatbot.jpg
    cover_image = models.CharField(max_length=200, blank=True,
                                   help_text="Static path, e.g. portfolio/img/cover-chatbot.jpg")
    video = models.CharField(max_length=200, blank=True,
                             help_text="Optional static path, e.g. portfolio/video/ai-media.mp4")

    # Links. Each button only shows when its link is filled in.
    github_url = models.URLField("GitHub link", blank=True)
    live_url = models.URLField("Live link", blank=True)
    live_label = models.CharField(max_length=50, blank=True,
                                  help_text='Live button text, e.g. "Ask Silly". Leave blank for "Open".')

    order = models.PositiveIntegerField(default=0, help_text="Lower numbers show first on Home")
    is_featured = models.BooleanField(default=True, help_text="Show on the Home page")
    date_added = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', 'title']

    def __str__(self):
        """Return a string representation of the project."""
        return self.title

    def get_absolute_url(self):
        return reverse('portfolio:project_detail', args=[self.slug])

    def tools_list(self):
        """Split the tools into a list, accepting " · " or commas."""
        return [t.strip() for t in self.tools_used.replace('·', ',').split(',') if t.strip()]

    def features_list(self):
        """Split the key features into a list, one per line."""
        return [f.strip() for f in self.key_features.splitlines() if f.strip()]


class ProjectImage(models.Model):
    """A screenshot for a project. Two or more become a coverflow."""
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='screenshots')
    path = models.CharField(max_length=200, help_text="Static path, e.g. portfolio/img/handyman.jpg")
    background_color = models.CharField(max_length=20, default='#000',
                                        help_text="Shown behind the image, e.g. #1f1f1f")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return self.path


class LearningTopic(models.Model):
    """A topic in the "Currently learning" list on the Skills page."""
    name = models.CharField(max_length=100)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']

    def __str__(self):
        return self.name


class Skill(models.Model):
    """A skill shown on the Skills page."""
    GROUP_CHOICES = [
        ('ai', 'AI & Automation'),
        ('web', 'Programming & Web'),
        ('data', 'Data & Analytics'),
        ('business', 'Business & Operations'),
    ]

    group = models.CharField(max_length=20, choices=GROUP_CHOICES)
    name = models.CharField(max_length=100)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']

    def __str__(self):
        return self.name


class ContactMessage(models.Model):
    """A message sent through the Contact page."""
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.created_at:%b %d, %Y}"
