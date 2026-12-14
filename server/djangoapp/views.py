import os
import requests
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.http import JsonResponse, HttpResponseBadRequest
from django.shortcuts import render, redirect
from django.views.decorators.http import require_POST
from .models import CarMake

DEALER_URL = os.getenv("DEALER_SERVICE_URL", "http://127.0.0.1:5001")
SENTIMENT_URL = os.getenv("SENTIMENT_SERVICE_URL", "http://127.0.0.1:5002")

DEMO_DEALERS = [
    {"id": 1, "full_name": "Best Cars of Kansas City", "city": "Kansas City", "state": "Kansas",
     "address": "1250 Market Street", "phone": "(800) 555-0101"},
    {"id": 2, "full_name": "Best Cars of Wichita", "city": "Wichita", "state": "Kansas",
     "address": "2400 East Central", "phone": "(800) 555-0102"},
    {"id": 3, "full_name": "Best Cars of Dallas", "city": "Dallas", "state": "Texas",
     "address": "800 Main Street", "phone": "(800) 555-0103"},
    {"id": 4, "full_name": "Best Cars of Denver", "city": "Denver", "state": "Colorado",
     "address": "90 Broadway", "phone": "(800) 555-0104"},
]
DEMO_REVIEWS = [
    {"id": 1, "dealer_id": 1, "name": "Jordan Lee", "review": "Fantastic services and friendly staff.", "sentiment": "positive"},
    {"id": 2, "dealer_id": 1, "name": "Morgan Reed", "review": "Great selection and a smooth experience.", "sentiment": "positive"},
    {"id": 3, "dealer_id": 3, "name": "Taylor Smith", "review": "The process was slow but the team was helpful.", "sentiment": "neutral"},
]

def service_get(path, fallback):
    try:
        response = requests.get(f"{DEALER_URL}{path}", timeout=2)
        response.raise_for_status()
        return response.json()
    except requests.RequestException:
        return fallback

def get_dealer_data():
    return service_get("/fetchDealers", DEMO_DEALERS)

def get_review_data(dealer_id):
    fallback = [item for item in DEMO_REVIEWS if item["dealer_id"] == int(dealer_id)]
    return service_get(f"/fetchReviews/dealer/{dealer_id}", fallback)

def home(request):
    dealers = get_dealer_data()
    return render(request, "djangoapp/home.html", {"dealers": dealers})

def about(request):
    return render(request, "djangoapp/about.html")

def contact(request):
    return render(request, "djangoapp/contact.html")

def login_view(request):
    if request.method == "POST":
        user = authenticate(request, username=request.POST.get("username", ""),
                            password=request.POST.get("password", ""))
        if user is not None:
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
            messages.error(request, "That username is already registered.")
        else:
            User.objects.create_user(username=username, password=password, email=email,
                                     first_name=first, last_name=last)
            messages.success(request, "Account created. Please log in.")
            return redirect("login")
    return render(request, "djangoapp/register.html")

def get_cars(request):
    cars = [{"make": make.name, "models": list(make.models.values("name", "year"))}
            for make in CarMake.objects.prefetch_related("models")]
    return JsonResponse(cars, safe=False)

def get_dealers(request):
    return JsonResponse(get_dealer_data(), safe=False)

def get_dealers_by_state(request, state):
    dealers = [dealer for dealer in get_dealer_data()
               if dealer.get("state", "").casefold() == state.casefold()]
    return JsonResponse(dealers, safe=False)

def dealers_by_state_page(request, state):
    dealers = [dealer for dealer in get_dealer_data()
               if dealer.get("state", "").casefold() == state.casefold()]
    return render(request, "djangoapp/home.html", {"dealers": dealers, "filtered_state": state})

def dealer_detail(request, dealer_id):
    dealers = get_dealer_data()
    dealer = next((d for d in dealers if int(d.get("id", 0)) == int(dealer_id)), None)
    if dealer is None:
        dealer = service_get(f"/fetchDealer/{dealer_id}", {})
    if not dealer:
        return render(request, "djangoapp/dealer.html", {"dealer": {}, "reviews": []}, status=404)
    return render(request, "djangoapp/dealer.html",
                  {"dealer": dealer, "reviews": get_review_data(dealer_id)})

def dealer_reviews(request, dealer_id):
    return JsonResponse(get_review_data(dealer_id), safe=False)

@login_required
def add_review_page(request, dealer_id):
    dealers = get_dealer_data()
    dealer = next((d for d in dealers if int(d.get("id", 0)) == int(dealer_id)), None)
    if not dealer:
        return redirect("home")
    if request.method == "POST":
        review_text = request.POST.get("review", "").strip()
        if not review_text:
            messages.error(request, "Please enter your review.")
        else:
            payload = {"dealer_id": int(dealer_id),
                       "name": request.user.get_full_name() or request.user.username,
                       "review": review_text}
            try:
                response = requests.post(f"{DEALER_URL}/insertReview", json=payload, timeout=5)
                response.raise_for_status()
            except requests.RequestException:
                # Keep a local demonstration review if the optional API is offline.
                DEMO_REVIEWS.insert(0, {"id": 1000 + len(DEMO_REVIEWS), **payload, "sentiment": "pending"})
            messages.success(request, "Your review has been posted.")
            return redirect("dealer_detail", dealer_id=dealer_id)
    return render(request, "djangoapp/review_form.html", {"dealer": dealer})

@login_required
@require_POST
def add_review(request):
    dealer_id = request.POST.get("dealer_id")
    return redirect("add_review_page", dealer_id=dealer_id)

def analyze_review(request, review_text):
    try:
        response = requests.post(f"{SENTIMENT_URL}/analyze", json={"text": review_text}, timeout=3)
        response.raise_for_status()
        return JsonResponse(response.json())
    except requests.RequestException:
        words = set(review_text.lower().replace(".", " ").split())
        positive = {"good", "great", "fantastic", "excellent", "love", "helpful", "friendly", "smooth"}
        negative = {"bad", "poor", "terrible", "hate", "awful", "slow", "rude"}
        score = len(words & positive) - len(words & negative)
        sentiment = "positive" if score > 0 else "negative" if score < 0 else "neutral"
        return JsonResponse({"text": review_text, "sentiment": sentiment, "score": score})
