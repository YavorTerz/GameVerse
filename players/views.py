from django.shortcuts import render, redirect, get_object_or_404
from django.apps import apps
from .forms import PlayerForm, PlayerEditForm


def create_player(request):
    if request.method == 'POST':
        form = PlayerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('games')
    else:
        form = PlayerForm()
        print(form.errors)

    return render(request, 'create-player.html', {'form': form})

def details_player(request):
    player = apps.get_model('players', 'Player')
    player = player.objects.first()
    if not player:
        return redirect('create_player')

    game = apps.get_model('games', 'Game')
    top_games = game.objects.filter(player=player).order_by('-level', 'title')[:3]

    return render(request, 'details-player.html', {
        'player': player,
        'top_games': top_games
    })

def edit_player(request):
    Player = apps.get_model('players', 'Player')
    player = Player.objects.first()
    if not player:
        return redirect('create_player')

    if request.method == 'POST':
        form = PlayerEditForm(request.POST, instance=player)
        if form.is_valid():
            form.save()
            return redirect('details_player')
    else:
        form = PlayerEditForm(instance=player)

    return render(request, 'edit-player.html', {'form': form, 'player': player})

def delete_player(request):
    player = apps.get_model('players', 'Player')
    player = player.objects.first()
    if not player:
        return redirect('create_player')

    if request.method == 'POST':
        player.delete()
        return redirect('index')

    return render(request, 'delete-player.html', {'player': player})