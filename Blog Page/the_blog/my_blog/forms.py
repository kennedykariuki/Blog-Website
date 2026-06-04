from django import forms
from my_blog.models import Article, Comment

class PostForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = [
            "title",
            # "author",
            "category",
            "body",
            "snippet",
            "header_image"

        ]
        widgets = {
            'title': forms.TextInput(attrs = { 'class' : 'form-control' , 'placeholder':'Enter your title'}),
            # 'author': forms.TextInput(attrs = { 'class' : 'form-control', 'value':'' ,'id':'elder' , 'type':'hidden'}),
            # 'author': forms.Select(attrs = { 'class' : 'form-control' }),
            'category': forms.Select(attrs = { 'class' : 'form-control' , 'placeholder':'Please choose a category' }),
            'body': forms.Textarea(attrs = { 'class' : 'form-control' }),
            'snippet': forms.Textarea(attrs = { 'class' : 'form-control' }),
        }

class UpdateForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = [
            "title",
            "body",
            "snippet"
        ]
        widgets = {
            'title': forms.TextInput(attrs = { 'class' : 'form-control' , 'placeholder':'Enter your title'}),
            'body': forms.Textarea(attrs = { 'class' : 'form-control' }),
            'snippet': forms.Textarea(attrs = { 'class' : 'form-control' })
        }

class AddCommentsForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = [
            "name",
            "body",
        ]