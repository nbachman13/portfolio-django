"""Rename fields to match the design and switch skills to the design's four groups.

Renaming keeps any data you already entered instead of deleting and re-creating the column.
"""
from django.db import migrations

# Old skill categories -> new groups
GROUP_MAP = {'ai': 'ai', 'programming': 'web', 'data': 'data', 'business': 'business'}


def convert_skill_groups(apps, schema_editor):
    Skill = apps.get_model('portfolio', 'Skill')
    # order_by() clears the old default ordering, which still names the renamed field.
    for old, new in GROUP_MAP.items():
        Skill.objects.order_by().filter(group=old).update(group=new)


class Migration(migrations.Migration):

    dependencies = [
        ('portfolio', '0001_initial'),
    ]

    operations = [
        migrations.RenameField('project', 'github_link', 'github_url'),
        migrations.RenameField('project', 'demo_link', 'live_url'),
        migrations.RenameField('project', 'image', 'cover_image'),
        migrations.RenameField('skill', 'category', 'group'),
        migrations.RunPython(convert_skill_groups, migrations.RunPython.noop),
    ]
