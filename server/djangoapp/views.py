import json, os, requests
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.http import JsonResponse, HttpResponseBadRequest
from django.shortcuts import render, redirect
from django.views.decorators.http import require_POST
from .models import CarMake, CarModel

DEALER_URL = os.getenv("DEALER_SERVICE_URL", "http://127.0.0.1:5001")
SENTIMENT_URL = os.getenv("SENTIMENT_SERVICE_URL", "http://127.0.0.1:5002")

def service_get(path, fallback):
    try:
        r = requests.get(f"{DEALER_URL}{path}", timeout=3)
        r.raise_for_status()
        return r.json()
    except Exception:
        return fallback

def home(request):
    dealers = service_get("/fetchDealers", [])
    return render(request, "djangoapp/home.html", {"dealers": dealers})

def about(request): return render(request, "djangoapp/about.html")
def contact(request): return render(request, "djangoapp/contact.html")

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username", "")
        password = request.POST.get("password", "")
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect("home")
        messages.error(request, "Invalid username or password.")
    return render(request, "djangoapp/login.html")

def logout_view(request):
    logout(request)
    return redirect("home")

def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")
        email = request.POST.get("email", "").strip()
        first = request.POST.get("first_name", "").strip()
        last = request.POST.get("last_name", "").strip()
        if not all([username, password, email, first, last]):
            messages.error(request, "Please complete all five fields.")
        elif User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
        else:
            User.objects.create_user(username=username, password=password, email=email,
                                     first_name=first, last_name=last)
            messages.success(request, "Account created. Please log in.")
            return redirect("login")
    return render(request, "djangoapp/register.html")

def get_cars(request):
    cars = [{"make": make.name, "models": [{"name": m.name, "year": m.year} for m in make.models.all()]}
            for make in CarMake.objects.prefetch_related("models")]
    return JsonResponse(cars, safe=False)

def get_dealers(request):
    return JsonResponse(service_get("/fetchDealers", []), safe=False)

def get_dealers_by_state(request, state):
    return JsonResponse(service_get(f"/fetchDealers/{state}", []), safe=False)

def dealer_detail(request, dealer_id):
    dealer = service_get(f"/fetchDealer/{dealer_id}", {})
    reviews = service_get(f"/fetchReviews/dealer/{dealer_id}", [])
    return render(request, "djangoapp/dealer.html", {"dealer": dealer, "reviews": reviews})

def dealer_reviews(request, dealer_id):
    return JsonResponse(service_get(f"/fetchReviews/dealer/{dealer_id}", []), safe=False)

@login_required
@require_POST
def add_review(request):
    payload = {
      "dealer_id": request.POST.get("dealer_id"),
      "name": request.user.get_full_name() or request.user.username,
      "review": request.POST.get("review", ""),
      "purchase": request.POST.get("purchase") == "on",
      "purchase_date": request.POST.get("purchase_date", ""),
      "car_make": request.POST.get("car_make", ""),
      "car_model": request.POST.get("car_model", ""),
    }
    if not payload["review"].strip(): return HttpResponseBadRequest("Review text is required")
    try:
        result = requests.post(f"{DEALER_URL}/insertReview", json=payload, timeout=5)
        result.raise_for_status()
        messages.success(request, "Your review was posted.")
        return redirect("dealer_detail", dealer_id=int(payload["dealer_id"]))
    except Exception as exc:
        return JsonResponse({"error": str(exc)}, status=502)

def analyze_review(request, review_text):
    try:
        r = requests.post(f"{SENTIMENT_URL}/analyze", json={"text": review_text}, timeout=5)
        r.raise_for_status()
        return JsonResponse(r.json())
    except Exception:
        text = review_text.lower()
        positive = ["good", "great", "fantastic", "excellent", "love", "helpful"]
        negative = ["bad", "poor", "terrible", "hate", "awful", "slow"]
        score = sum(w in text for w in positive) - sum(w in text for w in negative)
        sentiment = "positive" if score > 0 else "negative" if score < 0 else "neutral"
        return JsonResponse({"text": review_text, "sentiment": sentiment})
