from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegistrationForm
from .models import Participant
from django.db.models import Q

@login_required
def home_view(request):
    return render(request, "home.html")

def about_view(request):
    return render(request, "about.html")

def price_view(request):
    if request.method == 'POST':  
        return redirect('register')
    return render(request,"price.html")

def join_view(request):
    return render(request,"join.html")

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect("home")
        else:
            messages.error(request, "Invalid username or password.")
    return render(request, "login.html")

def logout_view(request):
    logout(request)
    return redirect("login")
from django.shortcuts import redirect

def register_view(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            participant = form.save()
            name = participant.name
            weight = participant.category  # assuming 'category' is weight
            return redirect('diet', name=name, weight=weight)
    else:
        form = RegistrationForm()
    return render(request, "register.html", {"form": form})


@login_required
def participant_list_view(request):
    query = request.GET.get("q")
    if query:
        participants = Participant.objects.filter(
            Q(name__icontains=query) | Q(email__icontains=query)
        )
    else:
        participants = Participant.objects.all()
    return render(request, "participant_list.html", {"participants": participants})

@login_required
def delete_view(request, id):
    participant = get_object_or_404(Participant, id=id)
    if request.method == "POST":
        participant.delete()
        messages.success(request, "Participant deleted successfully.")
        return redirect("participant_list")
    return render(request, "delete.html", {"participant": participant})


def update_view(request, id):
    participant = get_object_or_404(Participant, id=id)
    form = RegistrationForm(request.POST or None, request.FILES or None, instance=participant)
    if form.is_valid():
        form.save()
        messages.success(request, "Participant updated successfully.")
        return redirect("participant_list")
    return render(request, "update.html", {"form": form})

def diet_view(request, name, weight):
    if 20 <= weight < 40:
        category = 'underweight'
    elif 40 <= weight < 60:
        category = 'normalweight'
    elif 60 <= weight < 90:
        category = 'healthyweight'
    elif 90 <= weight < 150:
        category = 'overweight'
    else:
        category = 'invalid'

    return render(request, "diet.html", {"name": name, "category": category})