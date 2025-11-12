from django.contrib import admin
from .models import *
from django.contrib.auth import get_user_model
# Register your models here.

class AdminQuestion(admin.ModelAdmin):
    list_display = ("title", "author")
    search_fields = ("title", "detail")

admin.site.register(Question, AdminQuestion)

admin.site.register(Answer)
admin.site.register(Comment)

admin.site.register(Upvote)
admin.site.register(Downvote)
admin.site.register(get_user_model())