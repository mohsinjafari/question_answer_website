from django import forms


class AnswerForm(forms.Form):
    detail = forms.CharField(widget=forms.Textarea)


class QuestionForm(forms.Form):
    title = forms.CharField(max_length=400)
    detail = forms.CharField(widget= forms.Textarea())
    tags = forms.CharField(widget= forms.Textarea(
        attrs={"placeholder":"tag1,tag2,tag3..."}
    ),)


    def clean_tags(self):
        tags = self.cleaned_data["tags"]
        tag_list = [tag for tag in tags.split(",") if tag.strip()]

        if len(tag_list) == 0:
            self.add_error("tags", "Please Enter vaild tags")


        return tags



    