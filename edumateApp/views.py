from django.shortcuts import render
from .models import User
from .matching import find_matches
from django.http import Http404

def find_matches_view(request, user_id):
    try:
        current_user = User.objects.get(id=user_id)
    except User.DoesNotExist:
        raise Http404("User does not exist")

    all_users = list(User.objects.exclude(id=user_id).values())
    current_user_dict = User.objects.filter(id=user_id).values().first()

    matches = find_matches(current_user_dict, all_users)

    context = {
        'current_user': current_user,
        'matches': matches
    }
    return render(request, 'edumateApp/matches.html', context)
