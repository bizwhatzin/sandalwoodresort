# Sandalwood Resorts, Munnar

Landing page in Python Django. Needs Python 3.10 or newer.

## Run it on your computer

    python -m venv .venv
    source .venv/bin/activate        (Windows: .venv\Scripts\activate)
    pip install -r requirements.txt
    python manage.py migrate
    python manage.py createsuperuser
    python manage.py runserver

- Website: http://127.0.0.1:8000
- Staff login: http://127.0.0.1:8000/login (use the account from `createsuperuser`)
- Enquiries: http://127.0.0.1:8000/dashboard
- Correct or delete an enquiry, add staff accounts: http://127.0.0.1:8000/admin

New enquiries open WhatsApp with the message typed in, and the guest presses send. They are
not stored, so the dashboard only shows enquiries from before this change.
Change the number with `whatsapp` in `RESORT` (`config/settings.py`).
A new staff account needs "Staff status" ticked in the admin before it can log in.

## Change things

- Phone, address, map link: `RESORT` in `config/settings.py`
- Ask for the guest's phone number or not: `ASK_GUEST_PHONE` in `resort/content.py`
- Facilities, nearby places, route, photo list: `resort/content.py`
- Page layout: `resort/templates/resort/home.html`
- Colours and styling: `resort/static/resort/site.css`
- Photos: `resort/static/resort/img` (each has an 800 and a 1600 pixel version)

## Put it on Vercel

1. Import the GitHub repository at https://vercel.com/new
2. Add the environment variable `DJANGO_SECRET_KEY` (a long random text).
3. After the first deploy, open Storage, add a Postgres database (for example Neon)
   and connect it to the project. Check that it adds `DATABASE_URL`, then redeploy.
   This is only needed for the staff login. The website and WhatsApp enquiries work without it.
4. Create the staff account from your computer, using the database's own URL (PowerShell):

       $env:DATABASE_URL = "postgres://..."
       python manage.py createsuperuser
       Remove-Item Env:DATABASE_URL

For your own domain, also set `DJANGO_ALLOWED_HOSTS`. The database tables are updated
on every deploy (`vercel.json`).

## Put it on another host

Set `DJANGO_DEBUG=0`, `DJANGO_SECRET_KEY` and `DJANGO_ALLOWED_HOSTS`, then:

    python manage.py migrate
    python manage.py collectstatic --noinput
    gunicorn config.wsgi

Serve it over HTTPS. On hosts that wipe the disk on each deploy, use a hosted
database instead of SQLite, or staff accounts and older enquiries will be lost.

Run the checks with `python manage.py test`.
