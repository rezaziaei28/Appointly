from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from .models import Doctor, Specialty


class DoctorSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.8

    def items(self):
        return Doctor.objects.filter(is_active=True)

    def location(self, obj):
        return reverse('booking:doctor_detail', args=[obj.pk])

class SpecialtySitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.6

    def items(self):
        return Specialty.objects.filter(is_active=True)

    def location(self, obj):
        return reverse('booking:doctor_list') + f'?specialty={obj.slug}'

class StaticViewSitemap(Sitemap):
    priority = 0.5
    changefreq = 'daily'

    def items(self):
        return ['booking:home', 'booking:doctor_list', 'booking:about']

    def location(self, item):
        return reverse(item)