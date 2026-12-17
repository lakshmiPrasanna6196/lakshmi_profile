# Django Personal Portfolio CMS

A responsive personal portfolio website built with **Django + SQLite + HTML + CSS + Bootstrap 5**. All portfolio content is editable from Django Admin, including the profile photo, project images, and gallery pictures.

The visual direction is an original dark-and-gold portfolio layout inspired by the clean section-based presentation of ThemeWagon's free **iPortfolio** template. This project does not bundle or copy iPortfolio's template assets. See the reference links at the end.

## Features

- Public one-page portfolio: hero, about, skills, projects, education, experience, image gallery, contact form.
- Admin-managed content: Profile, Skills, Projects, Education, Experience, Gallery Images, Contact Messages.
- Upload profile photo, project thumbnails, and relevant gallery pictures through Admin.
- SQLite only. No PostgreSQL or MySQL configuration.
- Responsive Bootstrap 5 frontend and custom CSS.
- Contact form messages are saved in Admin.
- Basic production static-file handling with WhiteNoise.

## 1. Requirements

- Python 3.10 or newer
- Internet connection for installing packages and loading Bootstrap CDN / Google Fonts
- A modern browser

## 2. Run locally (Windows)

1. Extract the ZIP file.
2. Open the extracted `django_portfolio_cms` folder.
3. Open Command Prompt or PowerShell in that folder.
4. Create a virtual environment:

   ```powershell
   py -m venv .venv
   .venv\Scripts\activate
   ```

5. Install dependencies:

   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

6. Create the SQLite database tables:

   ```powershell
   python manage.py migrate
   ```

7. Create your private admin login:

   ```powershell
   python manage.py createsuperuser
   ```

   Enter your own username, email, and a strong password when prompted.

8. Start the development server:

   ```powershell
   python manage.py runserver
   ```

9. Open:
   - Website: http://127.0.0.1:8000/
   - Admin: http://127.0.0.1:8000/admin/

## 3. Run locally (macOS / Linux)

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` and `http://127.0.0.1:8000/admin/`.

## 4. Add your own content in Admin

Log in at `/admin/`.

1. **Profile**: create one record. Add your name, headline, introduction, about text, contact details, social links, and profile picture.
2. **Skills**: add each skill. Use a number from 0 to 100 for the progress display.
3. **Projects**: add title, summary, details, technologies, optional project image, and optional live/source links. Tick Featured for highlighted projects.
4. **Education**: add qualification, institution, dates/period, and description.
5. **Experience**: add roles, organizations, period, and description.
6. **Gallery images**: upload relevant photos and add captions.
7. **Contact messages**: messages submitted through the public form appear here. Mark them as read after reviewing.

Only records with **Is visible** enabled appear on the public website. You can edit or remove content at any time from Admin. Uploaded pictures are stored in the `media/` folder.

## 5. Free hosting on PythonAnywhere (SQLite)

PythonAnywhere offers a limited free Beginner account. Free-account limits and expiry can change; check the official free-account feature page before deploying. The free tier currently has one web app, limited CPU/disk, and a one-month web-app expiry, so it is suitable for a learning/personal demo rather than guaranteed permanent hosting.

### A. Create the account and upload

1. Create a Beginner account at https://www.pythonanywhere.com/.
2. Open **Consoles** and start a **Bash** console.
3. Upload this ZIP using the **Files** page, then unzip it in a Bash console:

   ```bash
   unzip django_portfolio_cms.zip
   cd django_portfolio_cms
   ```

   If the uploaded ZIP has a different name, use that exact filename.

### B. Create virtual environment and install

In the Bash console:

```bash
python3.10 -m venv ~/.virtualenvs/portfolio-env
source ~/.virtualenvs/portfolio-env/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

If Python 3.10 is not offered for your account, use a Python version available in the PythonAnywhere Web tab and compatible with the Django version in `requirements.txt`.

### C. Configure Django for the hosted domain

In the Bash console, replace `YOUR_USERNAME` with your PythonAnywhere username:

```bash
export DJANGO_DEBUG=False
export DJANGO_ALLOWED_HOSTS=YOUR_USERNAME.pythonanywhere.com
python manage.py migrate
python manage.py createsuperuser
python manage.py collectstatic --noinput
```

For a persistent production SECRET_KEY, generate one in the console:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Copy the generated value. In the PythonAnywhere Web tab, add environment variables if the account interface supports them:
- `DJANGO_SECRET_KEY` = the generated secret
- `DJANGO_DEBUG` = `False`
- `DJANGO_ALLOWED_HOSTS` = `YOUR_USERNAME.pythonanywhere.com`

Do not publish your secret key or admin password.

### D. Create the web app

1. Open the **Web** tab.
2. Choose **Add a new web app**.
3. Select your free `YOUR_USERNAME.pythonanywhere.com` domain.
4. Choose **Manual configuration** and a Python version compatible with your virtual environment.
5. In the **Virtualenv** field, enter:

   ```text
   /home/YOUR_USERNAME/.virtualenvs/portfolio-env
   ```

6. Open the WSGI configuration file linked on the Web tab. Replace its contents with the following, changing the username and project path:

   ```python
   import os
   import sys

   project_home = "/home/YOUR_USERNAME/django_portfolio_cms"
   if project_home not in sys.path:
       sys.path.insert(0, project_home)

   os.environ["DJANGO_SETTINGS_MODULE"] = "portfolio_project.settings"
   os.environ["DJANGO_DEBUG"] = "False"
   os.environ["DJANGO_ALLOWED_HOSTS"] = "YOUR_USERNAME.pythonanywhere.com"

   from django.core.wsgi import get_wsgi_application
   application = get_wsgi_application()
   ```

7. In the Web tab, add a **Static files** mapping:
   - URL: `/static/`
   - Directory: `/home/YOUR_USERNAME/django_portfolio_cms/staticfiles`

8. Add a media mapping:
   - URL: `/media/`
   - Directory: `/home/YOUR_USERNAME/django_portfolio_cms/media`

9. Click **Reload** in the Web tab.
10. Open `https://YOUR_USERNAME.pythonanywhere.com/`.

### E. Important SQLite and image notes

- This app uses only the local `db.sqlite3` file. Do not delete it after creating content.
- Keep the project and SQLite database in your home directory, not a temporary directory.
- Back up `db.sqlite3` and the `media/` folder regularly. They contain your content and uploaded images.
- The free account has storage and CPU limits. Resize very large photos before uploading.
- The free account's web app may expire after the currently documented period. Check PythonAnywhere's current limits and dashboard notices.

## 6. Updating the website after deployment

1. Open your PythonAnywhere Bash console.
2. Activate the virtual environment.
3. Go to the project directory.
4. Make code changes or upload updated project files.
5. Run migrations if models changed:

   ```bash
   python manage.py migrate
   python manage.py collectstatic --noinput
   ```

6. Click **Reload** in the PythonAnywhere Web tab.

For ordinary content updates, do not edit code: sign in to `https://YOUR_USERNAME.pythonanywhere.com/admin/` and update the relevant records.

## 7. Security checklist

- Use a strong, unique admin password.
- Keep `DJANGO_DEBUG=False` on the hosted site.
- Use a private `DJANGO_SECRET_KEY`; do not commit it to a public repository.
- Do not share your admin credentials.
- Keep backups of the database and uploaded media.
- This starter contact form includes CSRF protection and basic validation. For a public high-traffic site, add rate limiting/spam protection and configure email notifications.

## 8. Troubleshooting

- **`No module named django`**: activate the virtual environment and install `requirements.txt`.
- **Images do not display locally**: check that the upload completed and the file exists under `media/`; keep `DEBUG=True` locally.
- **Images do not display on hosting**: verify the `/media/` static mapping and its directory.
- **CSS is missing on hosting**: run `python manage.py collectstatic --noinput`, then check the `/static/` mapping.
- **DisallowedHost**: add the exact hosted domain to `DJANGO_ALLOWED_HOSTS`, then reload.
- **Admin login fails**: create/reset the superuser from the Bash console using `python manage.py createsuperuser`.

## ThemeWagon design reference

- ThemeWagon free portfolio templates: https://themewagon.com/?pa_price=free&post_type=product&swoof=1&woof_text=Portfolio+Website
- iPortfolio template information/source: https://github.com/themewagon/iPortfolio

The frontend here uses a similar portfolio structure and responsive Bootstrap styling, with its own HTML/CSS and Django template integration.
