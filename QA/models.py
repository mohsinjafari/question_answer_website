from django.db import models
from django.contrib.auth.models import User, AbstractUser
from django.contrib.auth import get_user_model
# Create your models here.



class Question(models.Model):
    author = models.ForeignKey(get_user_model(), on_delete= models.CASCADE, related_name="questions")
    title = models.CharField(max_length=400)
    detail = models.TextField()
    created_at = models.DateTimeField(auto_now_add= True)
    tags = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.title

class Answer(models.Model):
    question = models.ForeignKey(Question, models.CASCADE, related_name="answers")
    author = models.ForeignKey(get_user_model(), on_delete= models.CASCADE, related_name= "answers")
    detail = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)


class Comment(models.Model):
    answer = models.ForeignKey(Answer, models.CASCADE, related_name="comments")
    author = models.ForeignKey(get_user_model(), on_delete=models.CASCADE, related_name="comments")

    detail = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add= True)

class Upvote(models.Model):
    answer = models.ForeignKey(Answer, models.CASCADE, related_name="upvotes")
    author = models.ForeignKey(get_user_model(), on_delete=models.CASCADE, related_name="upvotes")


class Downvote(models.Model):
    answer = models.ForeignKey(Answer, models.CASCADE, related_name="downvotes")
    author = models.ForeignKey(get_user_model(), on_delete=models.CASCADE, related_name="downvotes")




