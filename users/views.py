from django.shortcuts import render, redirect
from django.http import HttpResponse, HttpResponseRedirect
from posts.models import *
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .forms import *

# Create your views here.

def user_login(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            user = authenticate(request, username = data['username'], password = data['password'])
            if user is not None:
                login(request, user)
                return HttpResponse('Login was successful.')
            else:
                return HttpResponse('Invalid login')
    else:
        form = LoginForm()
    return render(request, 'users/login.html', {'form': form})

def logout_user(request):
    logout(request)
    return render(request, 'users/logout.html')

@login_required # زمانی وارد این فانکشن میشود که لاگین کرده باشه
def index(request):
    user = request.user
    posts = Post.objects.filter(user = user)
    profile = Profile.objects.filter(user = user).first()
    return render(request, 'users/index.html', {'posts': posts, 'profile': profile})

def register(request):
    if request.method == 'POST':
        register_form = UserRegistrationForm(request.POST)
        if register_form.is_valid():
            new_user = register_form.save(commit = False)
            new_user.set_password(register_form.cleaned_data['password'])
            new_user.save()
            Profile.objects.create(user = new_user)
            return render(request, 'users/register_done.html')
    else:
        register_form = UserRegistrationForm()
    return render(request, 'users/register.html', {'register_form': register_form})

@login_required
def edit(request):
    profile, create = Profile.objects.get_or_create(user = request.user)
    if request.method == 'POST':
        user_form = UserEditForm(instance = request.user, data = request.POST)
        profile_form = ProfileEditForm(instance = profile, data = request.POST, files = request.FILES)
        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
    else:
        user_form = UserEditForm(instance = request.user)
        profile_form = ProfileEditForm(instance = request.user.profile)
    return render(request, 'users/edit.html', {'user_form': user_form, 'profile_form': profile_form})
        

