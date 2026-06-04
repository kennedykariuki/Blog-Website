from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseRedirect
from django.urls import reverse
from my_blog.models import Article, Category , Profile , Comment
from members.models import Member
from my_blog.forms import PostForm, UpdateForm, AddCommentsForm

# Create your views here.

def home(request):
    articles = Article.objects.all().order_by("-publication_date")
    members = Member.objects.all()
    cat_menu = Category.objects.all()
    user = request.user
    
    context = {
        "articles":articles,
        "members":members,
        "cat_menu":cat_menu,
        "user":user,
    }
    return render(request, "home.html", context)

# cat_menu view
def get_context_data(self, *args , **kwargs):
    cat_menu = Category.objects.all()
    context = super(home, self).get_context_data( *args , **kwargs)
    context["cat_menu"] = cat_menu
    return context

def article_details(request, pk):
    article_details = get_object_or_404(Article, id=pk)
    total_likes = article_details.total_likes()
    members = Member.objects.all()
    cat_menu = Category.objects.all()
    context = {
        "article_details":article_details,
        "members":members,
        "cat_menu":cat_menu,
        "total_likes":total_likes,
    }
    return render(request, "article_details.html", context)

@login_required
def add_post(request):
    cat_menu = Category.objects.all()
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            article = form.save(commit=False)
            article.author = request.user
            article.save()
            return redirect("article_details", pk = article.id)
    else:
        form = PostForm()
    context = {
        "form":form,
        "cat_menu":cat_menu
    }
    return render(request, "add_post.html", context)

@login_required
def update_post(request, pk):
    cat_menu = Category.objects.all()
    # Get the article to edit
    article = get_object_or_404(Article, id = pk)
    if request.method == "POST":
        form = UpdateForm(request.POST, instance=article)
        if form.is_valid():
            form.save()
            return redirect("article_details", pk = pk)
    else:
        form = UpdateForm(instance=article)
    context = {
        "form": form,
        "article": article,
        "cat_menu":cat_menu
    }
    return render(request, "update_post.html", context)

@login_required
def delete_post(request , pk):
    cat_menu = Category.objects.all()
    article = get_object_or_404(Article , id = pk)
    if request.method == "POST":
        article.delete()
        return redirect("home")
    context = {
        "article":article,
        "cat_menu":cat_menu
    }
    return render(request, "delete_post.html", context)

def category(request , cats):
    cat_menu = Category.objects.all()
    category_posts = Article.objects.filter(category__name = cats)
    members = Member.objects.all()
    context = {
        "category_posts":category_posts,
        "cats":cats,
        "members":members,
        "cat_menu":cat_menu
    }
    return render(request, "categories.html", context)

def like_post(request , pk):
    post = get_object_or_404(Article , id = pk)
    post.likes.add(request.user)
    return HttpResponseRedirect(reverse('article_details', args=[str(pk)]))

# def category_list(request):
#     cat_menu_list = Category.objects.all()
#     context = {
#         "cat_menu_list":cat_menu_list
#     }
#     return render(request, "category_list.html", context)

def add_comment(request, pk):
    comments = Comment.objects.all()
    articles = get_object_or_404(Article, pk = pk)
    if request.method == "POST":
        form = AddCommentsForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = articles
            comment.save()
            return redirect("article_details", pk =pk)
    else:
        form = AddCommentsForm()
    context = {
        "comments":comments,
        "articles":articles,
        "form":form
    }
    return render(request, "add_comment.html", context)

