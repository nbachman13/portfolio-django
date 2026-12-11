"""Load the portfolio's projects and skills into the database.

Run it with:  python manage.py load_portfolio

It is safe to run more than once: projects are matched by slug and skills by
name, then updated or created, so nothing is duplicated.

The text below is copied from the approved design (portfolio-design/index.html).

Business Problem, My Role, Biggest Challenge and What I Learned are left blank
on purpose. Blank sections are hidden on the site. Fill them in below (so they
survive every Render deploy) or in the admin. A blank value here never erases
what you already typed in the admin.
"""
from django.core.management.base import BaseCommand
from django.db import transaction

from portfolio.models import LearningTopic, Project, Skill

IMG = 'portfolio/img/'
VIDEO = 'portfolio/video/'

PROJECTS = [
    {
        'slug': 'chatbot',
        'title': 'AI Chatbot',
        'tool': 'Chatbase',
        'category': 'chatbot',
        'summary': 'Silly is a chatbot that answers any question about my class syllabi.',
        'tools_used': 'Chatbase',
        'key_features': [
            'Clear role and purpose set in its system prompt',
            'Answers facts only from its own knowledge',
            'A fixed reply when it doesn’t know, instead of guessing',
        ],
        'cover_image': IMG + 'cover-chatbot.jpg',
        'screenshots': [(IMG + 'silly.jpg', 'transparent')],
        'live_url': 'https://www.chatbase.co/mIaZBLYTFHuQPqeIPspQH/help',
        'live_label': 'Ask Silly',
    },
    {
        'slug': 'handyman',
        'title': 'Handyman Workflow',
        'tool': 'n8n agents',
        'category': 'automation',
        'summary': 'Four AI agents turn a repair request into a priced, scheduled job.',
        'tools_used': 'n8n · OpenAI · Gmail · Docker',
        'key_features': [
            'Intake agent structures the customer’s request',
            'Pricing agent adds travel fees by ZIP code and a rush surcharge',
            'Scheduling agent offers three open times',
            'Communications agent emails the quote through Gmail',
        ],
        'cover_image': IMG + 'cover-handyman.jpg',
        'screenshots': [
            (IMG + 'handyman.jpg', '#1f1f1f'),
            (IMG + 'handyman-form.jpg', '#fbfcfe'),
            (IMG + 'handyman-email.jpg', '#fff'),
        ],
    },
    {
        'slug': 'job-agent',
        'title': 'Job Search Agent',
        'tool': 'LangChain',
        'category': 'agent',
        'summary': 'Finds and tracks live job listings according to a user’s career goals.',
        'tools_used': 'Python · LangChain · OpenAI · Adzuna API · Google Sheets',
        'key_features': [
            'Searches Adzuna from plain-English requests',
            'Returns up to 10 structured listings',
            'Logs jobs to Google Sheets without duplicates',
            'Remembers the conversation; every prompt logged',
        ],
        'cover_image': IMG + 'cover-job-agent.jpg',
        'screenshots': [(IMG + 'job-agent.jpg', '#171717')],
        'live_url': 'https://docs.google.com/spreadsheets/d/1m92ShqypkKkZThFpOpo_76r_Bf9c7_vmQ3py0QHDTl0/edit?usp=sharing',
        'live_label': 'View',
    },
    {
        'slug': 'ai-media',
        'title': 'AI Media Project',
        'tool': 'CapCut AI',
        'category': 'media',
        'summary': ('A Halloween movie trailer where three friends on Baylor’s campus run into '
                    'bears that escaped their on-campus enclosure.'),
        'tools_used': 'CapCut AI',
        'key_features': [
            'Original Halloween story set on Baylor\u2019s campus',
            'Every scene generated with AI from written prompts',
            'Detailed prompts keep characters and bears consistent',
            'Edited into a 34-second trailer in CapCut',
        ],
        'cover_image': IMG + 'cover-ai-media.jpg',
        # With a video, the screenshot is used as the video's poster frame.
        'screenshots': [(IMG + 'ai-media.jpg', '#000')],
        'video': VIDEO + 'ai-media.mp4',
    },
    {
        'slug': 'court-commander',
        'title': 'Court Command',
        'tool': 'Pickleball tournament web app',
        'category': 'web',
        'summary': 'A pickleball tournament and league app for the Waco Regional Tennis Center.',
        'tools_used': 'Claude Code · Django · Next.js · TypeScript · Tailwind · Prisma',
        'key_features': [
            'Guided setup for levels and divisions',
            'A join code for every division',
            'Auto-scheduling across 8 courts, with every limit editable',
            'Live scores, standings and hot streaks',
        ],
        'cover_image': IMG + 'cover-court-commander.jpg',
        'screenshots': [(IMG + 'court-commander.jpg', '#000')],
        'github_url': 'https://github.com/nbachman13/courtcommand-django-project',
        'live_url': 'https://courtcommand-django-projectii.onrender.com',
        'live_label': 'Open Court Command',
    },
    {
        'slug': 'learning-log',
        'title': 'Learning Log',
        'tool': 'Django',
        'category': 'web',
        'summary': ('A Django web app where each user keeps a private log of the topics they’re '
                    'learning and notes on each one.'),
        'tools_used': 'Python · Django · Bootstrap · Render · VS Code',
        'key_features': [
            'Sign up, log in and log out with user accounts',
            'Create topics and add dated entries to each',
            'Each user sees only their own topics',
            'Deployed live on Render',
        ],
        'cover_image': IMG + 'cover-learning-log.jpg',
        'screenshots': [],
        'live_url': 'https://learninglog-s2sr.onrender.com',
        'live_label': 'Open Learning Log',
    },
]

# Sections you write yourself. Fill in any of these and re-run the command.
YOUR_WORDS = {
    'chatbot': {
        'business_problem': ('My course information was spread across separate syllabi, with no single place '
                             'to ask questions. I wanted one place to get answers on everything important, '
                             'from key dates to grading scales.'),
        'role': ('I built Silly on Chatbase, uploaded my course syllabi as its knowledge base, and trained it '
                 'to give relevant answers.'),
        'challenges': '',
        'lessons_learned': ('An AI is only as good as the context you give it. Without enough information, '
                            'its answers get worse.'),
    },
    'handyman': {
        'business_problem': ('Small handyman businesses spend hours reading requests, pricing jobs, finding open '
                             'times and writing emails, time they could spend on paid work.'),
        'role': ('I designed the workflow: a customer request form that feeds four AI agents for intake, '
                 'pricing, scheduling and communications, ending with a quote email sent through Gmail.'),
        'challenges': ('Connecting the APIs. Gmail kept rejecting the workflow until I enabled the Gmail API '
                       'and set up its sign-in correctly.'),
        'lessons_learned': 'Automating everyday business processes can make an impact in any industry.',
    },
    'job-agent': {
        'business_problem': ('Finding a job that matches your preferences is hard. The agent tracks salary, '
                             'location and qualifications to find the best match for you.'),
        'role': ('I designed the workflow, connecting an AI agent to the Adzuna job search API and a Google '
                 'Sheet that logs every result.'),
        'challenges': ('Searches returned zero results when my keywords were too specific, and the agent '
                       'returned only 5 of 10 jobs. I fixed it by keeping searches short and removing an '
                       'example that steered the AI toward fewer results.'),
        'lessons_learned': 'An AI agent is only as useful as the tools and data it connects to.',
    },
    'ai-media': {
        'business_problem': ('Video content used to take a full production team. I wanted to show how AI can '
                             'make a marketing-style trailer fast and at almost no cost.'),
        'role': 'I wrote the story, generated the scenes with AI, and edited them into a trailer in CapCut.',
        'challenges': 'Keeping the characters and bears looking consistent from scene to scene.',
        'lessons_learned': 'The more specific the prompt, the more consistent the AI\u2019s visuals.',
    },
    'court-commander': {
        'business_problem': ('The Waco Regional Tennis Center\u2019s current app, Swish, is hard to use and '
                             'can\u2019t change game limits or handle different rules for each division.'),
        'role': 'I wrote the PRD from the host\u2019s needs, designed the app, and published it live on the web.',
        'challenges': ('Building an accurate ranking system that works for any number of teams, ranking them by '
                       'wins, then head-to-head results, then points scored.'),
        'lessons_learned': 'A clear PRD makes building with AI faster, because the AI knows exactly what to build.',
    },
    'learning-log': {
        'business_problem': ('Learners need one private place to track the topics they\u2019re studying and '
                             'their notes on each.'),
        'role': ('I built the app in Django following my professor\u2019s lectures, added user accounts so each '
                 'person sees only their own topics, and deployed it live on Render.'),
        'challenges': ('My newer version of Django didn\u2019t match the one in the lectures, so logout and forms '
                       'broke, and a tester couldn\u2019t add entries on the live site. I tracked down each '
                       'difference and fixed it.'),
        'lessons_learned': 'Real users find problems that testing on my own doesn\u2019t.',
    },
}

# Skills by group, in the order the page shows them
SKILLS = [
    ('ai', ['n8n', 'LangChain', 'OpenAI API', 'Chatbase', 'Claude Code', 'CapCut AI']),
    ('web', ['Python', 'Django', 'JavaScript', 'Bootstrap', 'Git & GitHub', 'Render']),
    ('data', ['Tableau', 'Microsoft Office', 'SharePoint', 'Data visualization & dashboards', 'ERP', 'CRM']),
    ('business', ['Project management', 'Agile', 'Lean', 'Six Sigma', 'Supply chain operations',
                  'Cost & price analysis']),
]


# "Learning more about" topics on the Skills page, in order
LEARNING = ['The education system', 'Human-computer interaction', 'Design']


class Command(BaseCommand):
    help = "Load the portfolio's projects and skills (safe to run more than once)."

    @transaction.atomic
    def handle(self, *args, **options):
        for order, data in enumerate(PROJECTS, start=1):
            data = dict(data)
            slug = data.pop('slug')
            screenshots = data.pop('screenshots')
            data['key_features'] = '\n'.join(data['key_features'])
            data.setdefault('github_url', '')
            data.setdefault('live_url', '')
            data.setdefault('live_label', '')
            data.setdefault('video', '')
            data['order'] = order
            data['is_featured'] = True
            # Only copy your own sections when they're filled in, so a blank never erases admin edits.
            data.update({k: v for k, v in YOUR_WORDS.get(slug, {}).items() if v.strip()})

            project, created = Project.objects.update_or_create(slug=slug, defaults=data)

            # Replace the screenshots with the list above, in order.
            project.screenshots.all().delete()
            for i, (path, bg) in enumerate(screenshots, start=1):
                project.screenshots.create(path=path, background_color=bg, order=i)

            self.stdout.write(f"{'Created' if created else 'Updated'} project: {project.title}")

        # The skills list above is the full list: remove any skill not on it.
        Skill.objects.exclude(name__in=[n for _, names in SKILLS for n in names]).delete()
        order = 0
        for group, names in SKILLS:
            for name in names:
                order += 1
                skill, created = Skill.objects.update_or_create(
                    name=name, defaults={'group': group, 'order': order})
                self.stdout.write(f"{'Created' if created else 'Updated'} skill: {name}")

        for order, name in enumerate(LEARNING, start=1):
            topic, created = LearningTopic.objects.update_or_create(
                name=name, defaults={'order': order})
            self.stdout.write(f"{'Created' if created else 'Updated'} learning topic: {name}")

        self.stdout.write(self.style.SUCCESS(
            f'Done: {Project.objects.count()} projects, {Skill.objects.count()} skills, '
            f'{LearningTopic.objects.count()} learning topics.'))
