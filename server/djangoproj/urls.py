from djangoapp import views as dealer_views
from django.contrib.auth.views import LoginView
"""djangoproj URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('postreview/<int:dealer_id>', dealer_views.post_review_page, name='post_review_page'),
    path('dealer/<int:dealer_id>', dealer_views.dealer_details_page, name='dealer_details_page'),
    path('login', LoginView.as_view(
        template_name='Login.html',
        next_page='/dealers'
    ), name='login_page'),
    path('dealers', TemplateView.as_view(template_name="Dealers.html"), name='dealers'),
    path('contact', TemplateView.as_view(template_name="Contact.html"), name="contact"),
    path('about', TemplateView.as_view(template_name="About.html"), name="about"),
    path('admin/', admin.site.urls),
    path('djangoapp/', include('djangoapp.urls')),
    path('', TemplateView.as_view(template_name="Home.html")),
] + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
