from django.urls import path
from .views import *

urlpatterns = [
    path("", home_view, name = "home"),
    path("detail/<int:id>/", ques_detail, name = "ques_detail"),
    path("save-comment", save_comment, name = 'save-comment'),
    path("vote", vote, name = "vote"),

    
    
    # ask page
    path("ask/", question_view, name = "question"),
    # tag url
    path("tag/<str:tag>/", tag_view, name = "tag_view"),
    # tags page
    path("tags/", tags_view, name = "tags_view"),
    
]
