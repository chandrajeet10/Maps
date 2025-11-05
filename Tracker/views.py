from django.shortcuts import render

from rest_framework import generics
from django.utils.dateparse import parse_datetime
from django.utils.timezone import make_aware
from datetime import datetime
from .models import LiveLocation
from .serializers import LiveLocationSerializer


def index(request):
    return render(request, "index.html")

def map_view(request):
    return render(request, "map.html")


# Create location----- REST (optional; WebSocket already saves)
class UpdateLocationView(generics.CreateAPIView):
    queryset = LiveLocation.objects.all()
    serializer_class = LiveLocationSerializer

# Latest location
class UserLastLocationView(generics.RetrieveAPIView):
    serializer_class = LiveLocationSerializer

    def get_object(self):
        user_id = self.kwargs['user_id']
        return LiveLocation.objects.filter(user_id=user_id).latest('timestamp')


class UserLocationHistoryView(generics.ListAPIView):
    serializer_class = LiveLocationSerializer

    def get_queryset(self):
        user_id = self.kwargs['user_id']
        qs = LiveLocation.objects.filter(user_id=user_id).order_by('timestamp')
        frm = self.request.query_params.get('from')
        to = self.request.query_params.get('to')
        if frm:
            dt = parse_datetime(frm)
            if dt and dt.tzinfo is None:
                dt = make_aware(dt)
            if dt:
                qs = qs.filter(timestamp__gte=dt)
        if to:
            dt = parse_datetime(to)
            if dt and dt.tzinfo is None:
                dt = make_aware(dt)
            if dt:
                qs = qs.filter(timestamp__lte=dt)
        return qs

