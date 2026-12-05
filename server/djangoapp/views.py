# Uncomment the required imports before adding the code

# from django.shortcuts import render
# from django.http import HttpResponseRedirect, HttpResponse
# from django.contrib.auth.models import User
# from django.shortcuts import get_object_or_404, render, redirect
# from django.contrib.auth import logout
# from django.contrib import messages
# from datetime import datetime

from django.http import JsonResponse
from django.contrib.auth import login, authenticate
import logging
import json
from django.views.decorators.csrf import csrf_exempt
# from .populate import initiate


# Get an instance of a logger
logger = logging.getLogger(__name__)


# Create your views here.

# Create a `login_request` view to handle sign in request
@csrf_exempt
def login_user(request):
    # Get username and password from request.POST dictionary
    data = json.loads(request.body)
    username = data['userName']
    password = data['password']
    # Try to check if provide credential can be authenticated
    user = authenticate(username=username, password=password)
    data = {"userName": username}
    if user is not None:
        # If user is valid, call login method to login current user
        login(request, user)
        data = {"userName": username, "status": "Authenticated"}
    return JsonResponse(data)

# Create a `logout_request` view to handle sign out request
# def logout_request(request):
# ...

# Create a `registration` view to handle sign up request
# @csrf_exempt
# def registration(request):
# ...

# # Update the `get_dealerships` view to render the index page with
# a list of dealerships
# def get_dealerships(request):
# ...

# Create a `get_dealer_reviews` view to render the reviews of a dealer
# def get_dealer_reviews(request,dealer_id):
# ...

# Create a `get_dealer_details` view to render the dealer details
# def get_dealer_details(request, dealer_id):
# ...

# Create a `add_review` view to submit a review
# def add_review(request):
# ...


from django.contrib.auth import logout

def logout_request(request):
    username = request.user.username
    logout(request)
    return JsonResponse({
        "userName": username,
        "status": "Logged out"
    })


import os
import requests

def get_dealer_reviews(request, dealer_id):
    backend = os.getenv("backend_url", "http://localhost:3030")

    try:
        response = requests.get(
            f"{backend.rstrip('/')}/fetchReviews/dealer/{dealer_id}",
            timeout=15
        )
        response.raise_for_status()
        return JsonResponse({
            "status": 200,
            "reviews": response.json()
        })
    except requests.RequestException:
        return JsonResponse({
            "status": 502,
            "message": "Unable to retrieve dealer reviews"
        }, status=502)


import os
import requests

def get_dealerships(request):
    backend = os.getenv("backend_url", "http://localhost:3030")

    try:
        response = requests.get(
            f"{backend.rstrip('/')}/fetchDealers",
            timeout=15
        )
        response.raise_for_status()

        return JsonResponse({
            "status": 200,
            "dealers": response.json()
        })

    except requests.RequestException:
        return JsonResponse({
            "status": 502,
            "message": "Unable to retrieve dealerships"
        }, status=502)


def get_dealers_by_state(request, state):
    import os
    import requests

    backend = os.getenv("backend_url", "http://localhost:3030")

    try:
        response = requests.get(
            f"{backend.rstrip('/')}/fetchDealers/{state}",
            timeout=15
        )
        response.raise_for_status()

        return JsonResponse({
            "status": 200,
            "dealers": response.json()
        })

    except requests.RequestException:
        return JsonResponse({
            "status": 502,
            "message": "Unable to retrieve dealerships"
        }, status=502)


def dealer_details_page(request, dealer_id):
    import os
    import requests
    from django.shortcuts import render

    backend = os.getenv(
        "backend_url", "http://localhost:3030"
    ).rstrip("/")

    try:
        dealer_response = requests.get(
            f"{backend}/fetchDealer/{dealer_id}",
            timeout=15
        )
        dealer_response.raise_for_status()
        dealers = dealer_response.json()

        if not dealers:
            from django.http import Http404
            raise Http404("Dealership not found")

        dealer = dealers[0] if isinstance(dealers, list) else dealers

        review_response = requests.get(
            f"{backend}/fetchReviews/dealer/{dealer_id}",
            timeout=15
        )
        review_response.raise_for_status()

        return render(request, "DealerDetails.html", {
            "dealer": dealer,
            "reviews": review_response.json()
        })

    except requests.RequestException:
        from django.http import HttpResponse
        return HttpResponse(
            "Unable to retrieve dealership details",
            status=502
        )


from django.contrib.auth.decorators import login_required

@login_required(login_url="/login")
def post_review_page(request, dealer_id):
    import os
    import requests
    from django.shortcuts import render, redirect
    from django.http import Http404, HttpResponse

    backend = os.getenv(
        "backend_url", "http://localhost:3030"
    ).rstrip("/")

    try:
        response = requests.get(
            f"{backend}/fetchDealer/{dealer_id}",
            timeout=15
        )
        response.raise_for_status()
        dealers = response.json()

        if not dealers:
            raise Http404("Dealership not found")

        dealer = dealers[0] if isinstance(dealers, list) else dealers

    except requests.RequestException:
        return HttpResponse("Backend unavailable", status=502)

    context = {"dealer": dealer}

    if request.method == "POST":
        try:
            review = request.POST.get("review", "").strip()

            if not review:
                raise ValueError("Review cannot be empty.")

            purchase = request.POST.get("purchase") == "on"

            payload = {
                "name": request.user.username,
                "dealership": dealer_id,
                "review": review,
                "purchase": purchase,
                "purchase_date": request.POST.get("purchase_date") or "N/A",
                "car_make": request.POST.get("car_make") or "N/A",
                "car_model": request.POST.get("car_model") or "N/A",
                "car_year": int(request.POST.get("car_year") or 0)
            }

            result = requests.post(
                f"{backend}/insert_review",
                json=payload,
                timeout=15
            )
            result.raise_for_status()

            return redirect(f"/dealer/{dealer_id}")

        except (requests.RequestException, ValueError) as error:
            context["error"] = str(error)

    return render(request, "PostReview.html", context)


from .models import CarMake, CarModel

def get_cars(request):
    cars = [
        {
            "CarMake": car.car_make.name,
            "CarModel": car.name,
            "CarType": car.type,
            "CarYear": car.year,
            "dealer_id": car.dealer_id,
            "mileage": car.mileage
        }
        for car in CarModel.objects.select_related("car_make")
        .order_by("car_make__name", "name")
    ]
    return JsonResponse({"CarModels": cars})
