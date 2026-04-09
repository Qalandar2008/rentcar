from django.shortcuts import render
from django.views import View
from cars.models import Car
# Create your views here.
class HomeView(View):
    def get(self, request):
        return render(request, 'home.html')

class CarListView(View):
    def get(self, request):
        cars = Car.objects.all()
        return render(request, 'carlist.html', {'mashinalar': cars})

    