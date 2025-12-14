# Project Structure

Root files
- manage.py
- db.sqlite3
- requirments.txt
- How to Run.txt
- MacReq.txt

Top-level packages and apps
- TexttoImageGeneration/
  - __init__.py
  - settings.py
  - urls.py
  - views.py
  - wsgi.py
  - __pycache__/

- users/
  - __init__.py
  - admin.py
  - apps.py
  - forms.py
  - models.py
  - views.py
  - __pycache__/
  - migrations/
    - __init__.py
    - 0001_initial.py
    - __pycache__/

- admins/
  - __init__.py
  - apps.py
  - views.py
  - __pycache__/
  - migrations/
    - __init__.py
    - __pycache__/

Static, assets and templates
- assets/  (project-provided frontend assets)
- static/
  - css/
    - animate.min.css
    - bootstrap.min.css
    - jquery-ui.css
    - jquery.mCustomScrollbar.min.css
    - meanmenu.css
    - nice-select.css
    - normalize.css
    - owl.carousel.min.css
    - responsive.css
    - slick.css
    - style.css
  - icon/
  - images/
  - js/
    - bootstrap.bundle.min.js
    - custom.js
    - jquery-3.0.0.min.js
    - jquery.mCustomScrollbar.concat.min.js
    - jquery.min.js
    - jquery.validate.js
    - plugin.js
    - popper.min.js
  - templates/
    - AdminLogin.html
    - base.html
    - index.html
    - UserLogin.html
    - UserRegistrations.html
    - admins/
      - adminbase.html
      - AdminHome.html
      - viewregisterusers.html
    - users/
      - test_form_result.html
      - test_form.html
      - userbase.html
      - UserHomePage.html

Media and caches
- media/  (user uploads)
- __pycache__/  (multiple locations)

Notes
- This file mirrors the current workspace snapshot; update if files change.
