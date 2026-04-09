
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path

from cars.views import HomeView, CarListView


urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('carlist/', CarListView.as_view(), name='carlist'),
]

