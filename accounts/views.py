from django.shortcuts import render, redirect

from django.contrib.auth.decorators import user_passes_test
from .forms import RegisterForm
from django.contrib.auth import login
from django.contrib import messages
from QA.models import Question, Answer, Comment, Upvote, Downvote
from .forms import ProfileForm


# Create your views here.
def is_login(user):
    return not user.is_authenticated

@user_passes_test(is_login, login_url="home")
def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Successfully Registered!")
            return redirect("home")
    else:
        form = RegisterForm()
    
    return render(request, "registration/register.html", {'form' : form})




def profile_view(request):
    user = request.user

    # Fetch content related to the user
    questions = Question.objects.filter(author=user)
    answers = Answer.objects.filter(author=user)
    comments = Comment.objects.filter(author=user)
    upvotes = Upvote.objects.filter(author=user)
    downvotes = Downvote.objects.filter(author=user)

    # Profile form
    if request.method == "POST":
        form = ProfileForm(request.POST)
        if form.is_valid():
            user.username = form.cleaned_data["username"]
            user.first_name = form.cleaned_data["first_name"]
            user.last_name = form.cleaned_data["last_name"]
            user.bio = form.cleaned_data["bio"]
            user.location = form.cleaned_data["location"]
            user.save()
            messages.success(request, "Profile updated successfully.")
    else:
        form = ProfileForm(initial={
            "username": user.username,
            "first_name": user.first_name,
            "last_name": user.last_name,
            "bio": user.bio,
            "location": user.location
        })

    context = {
        "form": form,
        "questions": questions,
        "answers": answers,
        "comments": comments,
        "upvotes": upvotes,
        "downvotes": downvotes,
    }
    return render(request, "registration/profile.html", context)
