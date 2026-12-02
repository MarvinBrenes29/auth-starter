# Auth Starter

A reusable Django base with register, login (by username) and logout,
plus a simple protected home page. Styled with Tailwind CSS (standalone
binary, no Node required) and fully responsive.

## Features

- Custom user model (`accounts.User`) with a unique email
- Register, login and logout with Django's built-in auth views
- Protected home page (`@login_required`)
- Template inheritance: `base.html`, `auth_base.html`, `app_base.html`
- Automated tests for the auth flow

## Setup

```bash
# 1. Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Mac/Linux

# 2. Install dependencies
pip install -r requirements.txt

# 3. Create your .env file (generates a new SECRET_KEY automatically)
python setup_env.py

# 4. Create the database
python manage.py migrate
```

## Tailwind CSS

Download the standalone binary for your system from
https://github.com/tailwindlabs/tailwindcss/releases/latest, rename it to
`tailwindcss` (`tailwindcss.exe` on Windows) and place it in the project root.

```bash
./tailwindcss -i ./static/src/input.css -o ./static/css/output.css --watch
```

Keep it running in one terminal while `python manage.py runserver`
runs in another.

## Tests

```bash
python manage.py test
```

## Known limitations

- Usernames are case-sensitive (`Ana` and `ana` are different users).
  Emails are not: they are stored in lowercase.
- No password reset yet.

## Reusing it in a new project

Use this repository as a GitHub template (green "Use this template"
button), then rename the project and add your own apps.