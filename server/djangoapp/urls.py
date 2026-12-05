# Uncomment the imports before you add the code
from django.urls import path
from django.conf.urls.static import static
from django.conf import settings
from . import views

app_name = 'djangoapp'
urlpatterns = [
    path('get_cars', views.get_cars, name='get_cars'),
    path('get_dealers/<str:state>', views.get_dealers_by_state, name='get_dealers_by_state'),
    path('get_dealers', views.get_dealerships, name='get_dealerships'),
    path('dealer/<int:dealer_id>/reviews', views.get_dealer_reviews, name='get_dealer_reviews'),
    path(route='logout', view=views.logout_request, name='logout'),
    # # path for registration

    # path for login
    path(route='login', view=views.login_user, name='login'),

    # path for dealer reviews view

    # path for add a review view

] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
