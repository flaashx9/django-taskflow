from django.shortcuts import render, redirect
from .forms import RegisterForm, LoginForm
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

def signup_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']

            user = User.objects.create_user(
                username=username,
                email=email,
                password=password
            )

            if not user:
                messages.error(request, "Something went wrong, please try again later")

            login(request, user)
            messages.success(request, f"Welcome {request.user.username}!")

            return redirect('task')
    else:
        form = RegisterForm()


    return render(request, "accounts/signup.html", {
        'form':form
    })


def login_view(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        
        if form.is_valid():
            username = form.cleaned_data['username']        
            password = form.cleaned_data['password']        

            user = authenticate(request, username=username, password=password)

            if user is not None:
                login(request, user)
                messages.success(request, f"Welcome back, {request.user.username}!")

                return redirect('task')
            else:
                messages.error(request, "Invalid credentials")
    else:
        form = LoginForm()
    
    return render(request, "accounts/login.html", {
        'form': form
    })


@login_required
def logout_view(request):
    if request.method == "POST":
        logout(request)
        messages.success(request, "Logged out successfully.")

        return redirect("login")

    return redirect("task")