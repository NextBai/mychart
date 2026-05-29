from django.conf import settings
from django.shortcuts import render

def lobby(request):
    return render(request, 'base/lobby.html')

def room(request):
    room_name = request.GET.get('room', 'default-room').strip() or 'default-room'
    user_name = request.GET.get('name', 'Guest').strip() or 'Guest'

    context = {
        'room_name': room_name[:80],
        'user_name': user_name[:80],
        'agora_app_id': settings.AGORA_APP_ID,
        'agora_token': settings.AGORA_TEMP_TOKEN,
    }
    return render(request, 'base/room.html', context)
