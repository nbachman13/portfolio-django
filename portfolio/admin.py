from django.contrib import admin

from .models import Project, ProjectImage, Skill, LearningTopic, ContactMessage


class ProjectImageInline(admin.TabularInline):
    """Edit a project's screenshots right on the project's admin page."""
    model = ProjectImage
    extra = 1
    fields = ('path', 'background_color', 'order')


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'tool', 'category', 'order', 'is_featured', 'has_github', 'has_live')
    list_editable = ('order', 'is_featured')
    list_filter = ('category', 'is_featured')
    search_fields = ('title', 'summary', 'tools_used')
    prepopulated_fields = {'slug': ('title',)}
    inlines = [ProjectImageInline]
    fieldsets = (
        ('Basics', {'fields': ('title', 'slug', 'tool', 'summary', 'category', 'order', 'is_featured')}),
        ('Detail page sections (blank sections are hidden)', {'fields': (
            'business_problem', 'description', 'tools_used', 'key_features',
            'role', 'challenges', 'lessons_learned')}),
        ('Visuals', {'fields': ('cover_image', 'video')}),
        ('Links', {'fields': ('github_url', 'live_url', 'live_label')}),
    )

    @admin.display(boolean=True, description='GitHub')
    def has_github(self, obj):
        return bool(obj.github_url)

    @admin.display(boolean=True, description='Live link')
    def has_live(self, obj):
        return bool(obj.live_url)


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name', 'group', 'order')
    list_editable = ('group', 'order')
    list_filter = ('group',)


@admin.register(LearningTopic)
class LearningTopicAdmin(admin.ModelAdmin):
    list_display = ('name', 'order')
    list_editable = ('order',)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    """Messages from the Contact page: read them here, but they can't be added or changed."""
    list_display = ('name', 'email', 'phone', 'created_at', 'is_read')
    list_editable = ('is_read',)
    list_filter = ('is_read',)
    search_fields = ('name', 'email', 'message')
    readonly_fields = ('name', 'email', 'phone', 'message', 'created_at')

    def has_add_permission(self, request):
        return False
