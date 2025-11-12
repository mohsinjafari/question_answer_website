from django.shortcuts import render, redirect, get_object_or_404
from .models import *
from django.core.paginator import Paginator, PageNotAnInteger, EmptyPage
from django.http import JsonResponse
from .forms import *
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db.models import Count
# Create your views here.


def home_view(request):
    if "query" in request.GET:
        data = Question.objects.filter(title__icontains = request.GET["query"]).annotate(total_comment = Count("answers__comments"))
    else:
        data = Question.objects.annotate(total_comment = Count("answers__comments"))

    
    question_count = len(data)
    paginator = Paginator(data, 2)

    page_number = request.GET.get("page", 1)

    try:
        questions = paginator.page(page_number)
    except PageNotAnInteger:
        questions = paginator.page(1)
    
    except EmptyPage:
        if page_number < 0:
            questions = paginator.page(1)
        else:
            questions = paginator.page(paginator.num_pages)

    return render(request, "QA/home.html", {"questions" : questions, "caller" : "home", "question_count" : question_count})


def ques_detail(request, id):

    question = get_object_or_404(Question, id = id)
    tags = question.tags.split(",")
    answers = question.answers.all()
    if request.method == "POST":
        form = AnswerForm(request.POST)
        if form.is_valid():
            
            Answer.objects.create(author = request.user, question= question, detail = form.cleaned_data["detail"])
            messages.success(request, "Answer is submited")
            form = AnswerForm()
    else:
        form = AnswerForm()

    return render(request, "QA/detail.html", {"question" : question, "caller" : "detail",
                                               "tags" : tags, "answers" : answers,
                                               "form" : form})



def save_comment(request):
    if request.method == "POST":
        
        answer_id = request.POST["answer_id"]

        comment = request.POST['comment']
        answer = Answer.objects.get(id = answer_id)
        user = request.user

        Comment.objects.create(
            author = user,
            answer = answer, 
            detail = comment
        )
        return JsonResponse({"bool":True})
    return JsonResponse({"bool": False}, status=400)


def vote(request):
    if request.method == "POST":
        answer_id = request.POST.get("answer_id")
        vote_type = request.POST.get("vote")  # 'up' or 'down'
        answer = get_object_or_404(Answer, id=answer_id)
        user = request.user

        # بررسی رأی‌های قبلی کاربر
        upvote = Upvote.objects.filter(answer=answer, author=user).first()
        downvote = Downvote.objects.filter(answer=answer, author=user).first()

        if vote_type == "up":
            if upvote:  # اگر قبلاً upvote داده بود → حذف
                upvote.delete()
            else:
                if downvote:  # اگر قبلاً downvote داده بود → حذف
                    downvote.delete()
                Upvote.objects.create(answer=answer, author=user)

        elif vote_type == "down":
            if downvote:  # اگر قبلاً downvote داده بود → حذف
                downvote.delete()
            else:
                if upvote:  # اگر قبلاً upvote داده بود → حذف
                    upvote.delete()
                Downvote.objects.create(answer=answer, author=user)

        # شمارش نهایی رأی‌ها
        upvotes = answer.upvotes.count()
        downvotes = answer.downvotes.count()

        return JsonResponse({
            "success": True,
            "upvotes": upvotes,
            "downvotes": downvotes
        })

    return JsonResponse({"success": False}, status=400)







def question_view(request):
    if request.method == "POST":
        form = QuestionForm(request.POST)
        if form.is_valid():
            author = request.user
            tags = [tag.strip() for tag in form.cleaned_data["tags"].split(",")]

            Question.objects.create(author = author, detail = form.cleaned_data["detail"],
                                    title = form.cleaned_data["title"],
                                    tags = ",".join(tags))
            messages.success(request, "Question is submitted")
            return redirect("question")
    else:
        form = QuestionForm()
    return render(request, "QA/ask.html", {"form" : form})


# questions related to a tag

def tag_view(request, tag):
    data = Question.objects.filter(tags__icontains = tag).annotate(total_comment = Count("answers__comments"))
    paginator = Paginator(data, 2)
    question_count = len(data)
    page_number = request.GET.get("page", 1)

    questions = paginator.page(page_number)
    return render(request, "QA/tag.html", {"questions" : questions, "tag" : tag, "question_count": question_count})

# view for tags page
def tags_view(request):
    questions = Question.objects.all()

    tags = set()
    for ques in questions:
        temp = ques.tags.split(",")
        for tag in temp:
            if tag.strip():
                tags.add(tag.strip().title())
    tags_count = {tag: Question.objects.filter(tags__icontains=tag).count() for tag in tags}
    return render(request, "QA/tags.html", { "tags_count": tags_count})



