from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("contact/", views.contact, name="contact"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("register/", views.register_view, name="register"),
    path("get_cars/", views.get_cars, name="get_cars"),
    path("get_dealers/", views.get_dealers, name="get_dealers"),
    path("get_dealers/<str:state>", views.get_dealers_by_state, name="get_dealers_by_state"),
    path("dealers/state/<str:state>/", views.dealers_by_state_page, name="dealers_by_state_page"),
    path("dealer/<int:dealer_id>", views.dealer_detail, name="dealer_detail"),
    path("review/dealer/<int:dealer_id>", views.dealer_reviews, name="dealer_reviews"),
    path("dealer/<int:dealer_id>/review/", views.add_review_page, name="add_review_page"),
    path("add_review/", views.add_review, name="add_review"),
    path("analyze_review/<path:review_text>", views.analyze_review, name="analyze_review"),
]
