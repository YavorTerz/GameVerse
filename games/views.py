from django.shortcuts import render, redirect, get_object_or_404
from django.apps import apps
from .models import Game
from .forms import GameForm

def games_list(request):
    games = Game.objects.all().order_by('-level', 'title')  # Order by level desc, then title asc
    context = {
        'games': games,
    }
    return render(request, 'games.html', context)

def create_game(request):
    player = apps.get_model('players', 'Player')  # Dynamic model loading
    player = player.objects.first()
    if not player:
        return redirect('create_player')

    if request.method == 'POST':
        form = GameForm(request.POST)
        if form.is_valid():
            game = form.save(commit=False)
            game.player = player
            game.save()
            return redirect('games')
    else:
        form = GameForm()

    return render(request, 'create-game.html', {'form': form})

def details_game(request, pk):
    game = get_object_or_404(Game, pk=pk)
    return render(request, 'details-game.html', {'game': game})


def edit_game(request, pk):
    game = get_object_or_404(Game, pk=pk)

    if request.method == 'POST':
        form = GameForm(request.POST, instance=game)
        if form.is_valid():
            form.save()
            return redirect('details_game', pk=game.pk)
    else:
        form = GameForm(instance=game)

    return render(request, 'edit-game.html', {'form': form, 'game': game})

def delete_game(request, pk):
    game = get_object_or_404(Game, pk=pk)

    if request.method == 'POST':
        game.delete()
        return redirect('games')

    return render(request, 'delete-game.html', {'game': game})