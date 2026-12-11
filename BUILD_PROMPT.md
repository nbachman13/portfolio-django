# Build my AI Portfolio in Django: instructions for Claude Code

## Who I am and what this is
I'm Nathan, an MIS student at Baylor. This is my final project for MIS 4357 Principles of AI: a professional **AI Portfolio Website built with Django**, deployed on **Render**, that I'll walk through in a mock interview with industry professionals.

The **finished design** is in the `portfolio-design/` folder next to this file:
- `portfolio-design/index.html`: the complete approved site (all pages, styles, coverflow script and project content). **Match it exactly.**
- `portfolio-design/img/`: screenshots, project covers, headshot
- `portfolio-design/video/ai-media.mp4`: the AI Media trailer

Open `index.html` in a browser to see it. It's a single file that switches pages with `#hash` links. In Django, each page becomes a real URL.

## How I want to work
- **I already started this Django project** in this folder (Django 5.2, `django-bootstrap5`, a virtual environment named `portfolio_env`, models `Project`, `Skill`, `ContactMessage`, and a superuser `nathanbachman`). **Build on what's here; don't start over** or delete my work without asking.
- Work in the **phases below**. **Stop after each phase**, tell me exactly what to run and what I should see, and wait for me to say "next."
- Explain changes in plain language. I'm a business student; I need to understand my code well enough to explain it in an interview.
- I'm on a **Mac** (zsh). Give Mac terminal commands.
- **Never push to GitHub without asking me.** Never put secrets in the repo.

## Rubric requirements (must all be met)
1. Pages: **Home, About, Projects, individual Project Detail pages, Skills, Resume, Contact**
2. Use Django **models, views, templates, and authentication** where appropriate
3. At least one model storing project info (title, summary, description, category, tools_used, challenges, lessons_learned, image, links)
4. Each project detail page has: Title, One-Sentence Summary, Business Problem, Tools Used, Key Features, My Role, Biggest Challenge, What I Learned, Screenshot or Visual, GitHub or Demo link (if available)
5. Clean, professional, consistent, easy to navigate
6. Submitted as a **GitHub repo link** and a **live Render link**

## Design rules
- Reproduce `index.html`'s look exactly: the same CSS, Inter font, colors (white/black with light and dark mode), Apple-style blue accent, spacing, rounded corners, sticky blurred header, and footer.
- Move the CSS into `static/portfolio/css/site.css` and the JavaScript (coverflow) into `static/portfolio/js/coverflow.js`. Keep the coverflow behavior identical: flat cards, snap scrolling, ‹ › buttons, dots, arrow keys.
- Put all images and the video in `static/portfolio/` (`img/`, `video/`), **not** media uploads, because Render's free plan wipes uploaded files on every deploy.
- Use one `base.html` with the header and footer; every page extends it. Highlight the current page in the nav like the design does.
- `django-bootstrap5` can stay installed, but the look comes from the design's CSS, not default Bootstrap styling.

## Data model (extend my existing models with migrations)
**Project**: `title`, `slug` (unique, used in URLs), `tool` (short label shown on the cover, e.g. "n8n agents"), `summary` (one sentence), `business_problem`, `tools_used`, `key_features` (one feature per line), `role`, `challenges`, `lessons_learned`, `cover_image` (static path), `screenshots` (see below), `video` (static path, optional), `github_url`, `live_url`, `live_label` (button text, e.g. "Ask Silly"), `order`, `is_featured`.
- Screenshots: a related **ProjectImage** model (`project`, `path`, `background_color`, `order`). One image shows as a single large picture; two or more become the coverflow, exactly like the design.
- **Empty sections are hidden** on the detail page (as in the design), so I can fill in Business Problem, My Role, Biggest Challenge and What I Learned later from the admin.
- Show the GitHub button only when `github_url` is set, and the live button only when `live_url` is set.

**Skill**: `group` (AI, Data, Web, Business), `name`, `order`. Keep these in the database even though the Skills page is simple.

**ContactMessage**: `name`, `email`, `phone` (optional), `message`, `created_at`. Read-only list in the admin.

## Content
Load all content from `index.html` with a **management command** `python manage.py load_portfolio` that's safe to run more than once (update or create by slug). It covers:
- The 6 projects (the `P` array in the page's script): AI Chatbot, Handyman Workflow, Job Search Agent, AI Media Project, Court Command, Learning Log, with their summaries, tools, key features, links, screenshots, covers and video
- Skills (the `S` array)
- Copy the Resume, About and Home text exactly as written in the HTML

## Pages and URLs
| Page | URL | Notes |
|---|---|---|
| Home | `/` | Line "Six projects by Nathan Bachman, Baylor MIS '27.", coverflow of all projects (`order`), "All projects ›" |
| About | `/about/` | Headshot, "Hi, I'm Nathan.", Baylor fact |
| Projects | `/projects/` | Title "Projects", subtext "MIS 4357 Principles of AI", coverflow in **alphabetical order** |
| Project detail | `/projects/<slug>/` | Matches the design's detail page; "‹ Projects" back link |
| Skills | `/skills/` | Groups with chips |
| Resume | `/resume/` | Resume sections exactly as in the design |
| Contact | `/contact/` | Heading "Chat?", form with Name, Email, Phone (optional), Message, Send |

Contact form: a Django `ModelForm`, POST with CSRF, saves to `ContactMessage`, then shows a short success message on the page ("Thanks! I'll get back to you soon.") and clears the form. Show field errors inline.

Footer links: LinkedIn `https://www.linkedin.com/in/nathan-bachman/`, GitHub `https://github.com/nbachman13`, Email → `/contact/`.

## Authentication
- Use the Django **admin** (login required) to add and edit projects, skills and screenshots and to read contact messages. Register all models with helpful list columns.
- Explain to me in one paragraph how this meets "authentication where appropriate," so I can say it in the interview.

## Deployment (Render)
- `SECRET_KEY` and `DEBUG` come from environment variables (`.env` locally via `python-dotenv`; never committed). DEBUG is on only when `DEBUG=True`.
- `ALLOWED_HOSTS` and `CSRF_TRUSTED_ORIGINS` include `.onrender.com`.
- Use **WhiteNoise** for static files and **gunicorn** to run the site.
- Add a `build.sh` that installs requirements, runs `collectstatic --no-input`, `migrate`, and `load_portfolio`.
- Pin versions in `requirements.txt` to what's installed (avoid the version mismatch I hit on my Learning Log).
- `.gitignore`: `.env`, `portfolio_env/`, `__pycache__/`, `*.pyc`, `db.sqlite3`, `staticfiles/`.
- At the end, give me **exact Render settings** (Build Command, Start Command, environment variable names) and the steps to create a new GitHub repo and connect it.

## Phases (stop after each one)
0. **Inspect**: tell me what's already in this project (apps, models, URLs, templates, settings) and your plan. No changes yet.
1. **Settings and static setup**: env-based SECRET_KEY and DEBUG, WhiteNoise, static folders; copy the design's images and video into static.
2. **Models and admin**: extend the models, run migrations, register them in the admin.
3. **Content**: write `load_portfolio` and run it; I check the admin.
4. **Base template and Home**: CSS and JS files, `base.html`, the Home page with coverflow.
5. **Projects and Project detail.**
6. **About, Skills, Resume.**
7. **Contact** form saving to the database.
8. **Check against the design**: compare every page to `index.html` in light and dark mode and at phone width, and fix differences.
9. **Deploy prep**: build.sh, requirements, .gitignore, and the GitHub and Render steps for me. Ask before pushing.
10. **Rubric check**: go through the rubric list above and tell me what's met and what content I still need to add in the admin.
