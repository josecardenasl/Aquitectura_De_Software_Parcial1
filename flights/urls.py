# flights/urls.py
from django.urls import path
from .views import IndexView, RegisterFlightView, ListFlightsView, FlightStatsView

urlpatterns = [
    path('', IndexView.as_view(), name='index'),
    path('register/', RegisterFlightView.as_view(), name='register_flight'),
    path('list/', ListFlightsView.as_view(), name='list_flights'),
    path('stats/', FlightStatsView.as_view(), name='flight_stats'),
]

