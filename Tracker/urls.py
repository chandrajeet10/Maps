from django.urls import path
from .views import map_view
from .views import (
    UpdateLocationView,
    UserLastLocationView,
    UserLocationHistoryView,
    index,   # 👈 render index.html
)


urlpatterns = [
    path("", index, name="index"),   # frontend at /
    path("update/", UpdateLocationView.as_view(), name="update_location"),
    path("last/<int:user_id>/", UserLastLocationView.as_view(), name="last_location"),
    path("history/<int:user_id>/", UserLocationHistoryView.as_view(), name="location_history"),
    path("map/", map_view, name="map"),
]
