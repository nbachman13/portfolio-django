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

    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    summary = models.CharField(max_length=300)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    business_problem = models.TextField()
    description = models.TextField(blank=True)
    tools_used = models.CharField(max_length=300, help_text="Separate tools with commas")
    key_features = models.TextField(help_text="One feature per line")
    role = models.TextField()
    challenges = models.TextField()
    lessons_learned = models.TextField()
    image = models.CharField(max_length=200, blank=True,
                             help_text="Path inside the static folder, e.g. images/chatbot.png")
    github_link = models.URLField(blank=True)
    demo_link = models.URLField(blank=True)
    order = models.PositiveIntegerField(default=0)
    date_added = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', 'title']

    def __str__(self):
        """Return a string representation of the project."""
        return self.title

    def get_absolute_url(self):
        return reverse('portfolio:project_detail', args=[self.slug])

    def tools_list(self):
        """Split the comma-separated tools into a list."""
        return [t.strip() for t in self.tools_used.split(',') if t.strip()]

    def features_list(self):
        """Split the key features into a list, one per line."""
        return [f.strip() for f in self.key_features.splitlines() if f.strip()]


class Skill(models.Model):
    """A skill shown on the Skills page."""
    CATEGORY_CHOICES = [
        ('ai', 'AI & Automation'),
        ('programming', 'Programming & Web'),
        ('data', 'Data & Analytics'),
        ('business', 'Business & Project Management'),
    ]

    name = models.CharField(max_length=100)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['category', 'order', 'name']

    def __str__(self):
        return self.name


class ContactMessage(models.Model):
    """A message sent through the Contact page."""
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.created_at:%b %d, %Y}"
# Create your models here.
