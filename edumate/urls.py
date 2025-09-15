from django.contrib import admin
from django.urls import path
from edumateApp.views import find_matches_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('match/<int:user_id>/', find_matches_view, name='find_matches'),
]
