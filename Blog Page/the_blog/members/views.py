# members/views.py
from django.shortcuts import render, redirect , get_object_or_404
from django.contrib.auth import login as auth_login
from django.contrib.auth import logout as auth_logout
from django.contrib.auth.forms import AuthenticationForm, PasswordChangeForm
from django.contrib.auth.decorators import login_required
from members.forms import RegisterForm, UpdateUserForm, UpdateMemberForm, EditProfileForm , CreateProfileForm
from members.models import Member
from my_blog.models import Profile

def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            Member.objects.create(
                user=user,
                first_name=form.cleaned_data['first_name'],
                last_name=form.cleaned_data['last_name']
            )
            auth_login(request, user)
            return redirect("login")
    else:
        form = RegisterForm()
    context = {
        "form": form
    }
    return render(request, "register.html", context)

def login(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            auth_login(request, user)
            return redirect("home")
    else:
        form = AuthenticationForm()
    context = {
        "form": form
    }
    return render(request, "login.html", context)

def logout(request):
    auth_logout(request)
    return redirect("login")

def edit_user_details(request):
    user = request.user
    member = get_object_or_404(Member, user = user) 
    if request.method == "POST":
        user_form = UpdateUserForm(request.POST, instance = user)
        member_form = UpdateMemberForm(request.POST , instance = member)
        if user_form.is_valid() and member_form.is_valid() :
            user_form.save()
            member_form.save()
    else:
        user_form = UpdateUserForm( instance = user )
        member_form = UpdateMemberForm( instance = member)
    context = {
        "user_form":user_form,
        "member_form":member_form
    }
    return render(request, "edit_user_details.html", context)

@login_required
def change_password(request):
    user = request.user
    data = request.POST
    if request.method == "POST":
        form = PasswordChangeForm(user = user , data = data)
        if form.is_valid():
            form.save()
            return redirect("password_success")
    else:
        form = PasswordChangeForm( user = user )
    context = {
        "form":form
    }
    return render(request, "change_password.html", context)

def password_success(request):
    context = {}
    return render(request, "password_success.html", context)

def create_profile(request):
    user = request.user
    if request.method == "POST":
        form = CreateProfileForm(request.POST, request.FILES)
        if form.is_valid():
            profile = form.save(commit=False)  # Don't save to DB yet
            profile.user = user  # Assign the current logged-in user
            profile.save()  # Now save to DB
            return redirect("home")
    else:
        form = CreateProfileForm()
    context = {
        "form":form,
        "user":user
    }
    return render(request, "create_profile.html", context)

def display_profile(request, pk):
    profile = get_object_or_404(Profile, id=pk)
    context = {
        "profile":profile,
    }
    return render(request, "display_profile.html", context)

@login_required
def edit_profile(request):
    user = request.user
    profile = get_object_or_404(Profile, user=user)
    if request.method == "POST":
        form = EditProfileForm(request.POST, request.FILES, instance = profile )
        if form.is_valid():
            form.save()
            return redirect("display_profile", pk = profile.id)
    else:
        form = EditProfileForm( instance = profile )
    context = {
        "form":form,
        "user":user,
        "profile":profile
    }
    return render(request, "edit_profile.html", context)