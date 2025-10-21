from django.apps import apps

def player_exists(request):
    try:
        Player = apps.get_model("players", "Player")
        exists = Player.objects.exists()
    except LookupError:
        exists = False
    return {"player_exists": exists}