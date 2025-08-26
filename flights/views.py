# flights/views.py
from django.views import View
from django.shortcuts import render, redirect
from .models import Flight
from .forms import FlightForm


class IndexView(View):
    def get(self, request):
        return render(request, 'index.html')


class RegisterFlightView(View):
    def get(self, request):
        form = FlightForm()
        return render(request, 'register.html', {'form': form})

    def post(self, request):
        form = FlightForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('list_flights')
        return render(request, 'register.html', {'form': form})


class ListFlightsView(View):
    def get(self, request):
        flights = Flight.objects.all().order_by('precio')
        return render(request, 'list.html', {'flights': flights})


class FlightStatsView(View):
    def get(self, request):
        national_flights = Flight.objects.filter(type='Nacional')
        international_count = Flight.objects.filter(type='Internacional').count()
        national_count = national_flights.count()

        if national_count > 0:
            total_price = sum(f.precio for f in national_flights)
            avg_national_price = total_price / national_count
        else:
            avg_national_price = None

        return render(request, 'stats.html', {
            'national_count': national_count,
            'international_count': international_count,
            'avg_national_price': avg_national_price
        })




