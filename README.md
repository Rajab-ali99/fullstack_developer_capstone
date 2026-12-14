## Project Details

- **Repository Name:** Final-Project

- **Project Name:** Best Cars – Full Stack Dealership Application
- **Course:** Full Stack Application Development Capstone Project
- **Organization:** IBM

# Best Cars — Full Stack Application Development Capstone

Educational starter implementation for the IBM Full Stack Application Development Capstone.
It follows the assignment scenario: Django website + React UI, Node/Express dealer/review API,
MongoDB-compatible service layer, sentiment-analysis microservice, and GitHub Actions CI.

> This is a runnable starter project, not proof of cloud deployment. You must run it, push it
> to your own public GitHub repository, and capture your own terminal/browser/deployment evidence.
> Cloud URLs, credentials, and screenshots are intentionally not fabricated.

## Project structure

- `server/` — Django site, authentication, SQLite car inventory, proxy endpoints, templates/static pages
- `server/database/` — Express API with sample dealers/reviews and optional MongoDB support
- `server/djangoapp/microservices/sentiment/` — Flask sentiment API (local fallback)
- `server/frontend/` — React source components used for registration and dynamic dealership views
- `.github/workflows/` — CI checks
- `docker-compose.yml` — MongoDB + Express + sentiment service for local development

## Requirements

Python 3.10+, Node.js 18+, npm, Git. Docker Desktop is optional but recommended.

## 1. Run Django

```bash
cd server
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
# source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

Open http://127.0.0.1:8000/

Create an admin account:
```bash
python manage.py createsuperuser
```
Admin: http://127.0.0.1:8000/admin/

## 2. Run the Node/Express service

In another terminal:
```bash
cd server/database
npm install
npm start
```
API health: http://127.0.0.1:5001/health
All dealers: http://127.0.0.1:5001/fetchDealers

The service starts with deterministic demo data. Set `MONGODB_URI` to use MongoDB;
without it, it uses the included in-memory demo dataset.

## 3. Run the sentiment service

In another terminal:
```bash
cd server/djangoapp/microservices/sentiment
python -m venv .venv
# activate the venv, then:
pip install -r requirements.txt
python app.py
```
Health: http://127.0.0.1:5002/health

Django defaults to these local service URLs. Override them in `server/.env` if needed:
```env
DEALER_SERVICE_URL=http://127.0.0.1:5001
SENTIMENT_SERVICE_URL=http://127.0.0.1:5002
DJANGO_SECRET_KEY=replace-this-for-deployment
DEBUG=True
```

## 4. Run React frontend source (optional development)

```bash
cd server/frontend
npm install
npm start
```
The React source is also included in Django's static build output for the assignment's
source-review tasks. Django templates provide a working fallback UI without running React.

## 5. Docker Compose

From the repository root:
```bash
docker compose up --build
```
This starts MongoDB, Express, and sentiment service. Run Django separately using step 1.
For a fully containerized deployment, see `server/Dockerfile`.

## 6. GitHub

Create an empty public repository on GitHub, then from this folder:
```bash
git init
git add .
git commit -m "Complete full stack dealership capstone starter"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
git push -u origin main
```
Use the real URL of your README and source files when submitting.

## Assignment evidence checklist

The course rubric can vary by lab version. The screenshots you shared ask for evidence such as:
- README project details / public GitHub URL
- Django development server terminal output
- About and Contact pages
- login and logout cURL output
- React Register component with five fields
- dealer/review API cURL output
- admin login/logout
- all car makes/models
- sentiment analysis response
- dealer list before/after login and state filter
- dealer detail/reviews, review submission and posted review
- GitHub Actions workflow success
- deployment URL and screenshots of deployed pages

Do not submit sample output as real evidence. Use the commands below to generate real output:
```bash
# In another terminal while Django is running:
curl -i http://127.0.0.1:8000/get_dealers/
curl -i http://127.0.0.1:8000/get_dealers/Kansas
curl -i http://127.0.0.1:8000/get_cars/
curl -i http://127.0.0.1:8000/dealer/1
curl -i http://127.0.0.1:8000/review/dealer/1
curl -i http://127.0.0.1:8000/analyze_review/Fantastic%20services
```

For authenticated endpoints, first login using the form at `/login/` or use the Django session
cookie returned by the login POST. Admin credentials must be created by you locally.
