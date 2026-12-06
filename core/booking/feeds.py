from django.contrib.syndication.views import Feed
from django.urls import reverse
from .models import Doctor

class LatestDoctorsFeed(Feed):
    title = "پزشکان جدید"
    link = "/doctors/"
    description = "لیست پزشکانی که اخیرا به سایت اضافه شدند."

    def items(self):
        return Doctor.objects.filter(is_active=True).order_by('-id')[:10]

    def item_title(self, item):
        return f"دکتر {item.first_name} {item.last_name}"

    def item_description(self, item):
        return item.specialty.name

    def item_link(self, item):
        return reverse('booking:doctor_detail', args=[item.pk])