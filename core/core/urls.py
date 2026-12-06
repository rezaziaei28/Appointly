"""
URL configuration for core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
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
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.sitemaps.views import sitemap

from booking.sitemaps import DoctorSitemap, SpecialtySitemap, StaticViewSitemap
from booking.feeds import LatestDoctorsFeed

sitemaps = {
    'doctors': DoctorSitemap,
    'specialties': SpecialtySitemap,
    'static': StaticViewSitemap,
}



urlpatterns = [
    path('admin/', admin.site.urls),

    # include to my apps
    path('', include('booking.urls')),
    path('accounts/', include('accounts.urls')),   
    path('panel/', include('panel.urls')),

    # robots.txt
    path('robots.txt', include('robots.urls')),

    # sitemaps
    path('sitemap.xml', sitemap, {'sitemaps': sitemaps}, name='django.contrib.sitemaps.views.sitemap'),

    # rss feilds
    path('rss/', LatestDoctorsFeed(), name='latest_doctors_feed'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
