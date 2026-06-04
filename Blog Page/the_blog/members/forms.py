from django.contrib.auth.forms import UserCreationForm, PasswordChangeForm
from django.contrib.auth.models import User
from django import forms
from members.models import Member
from my_blog.models import Profile


class RegisterForm(UserCreationForm):
    first_name = forms.CharField(max_length=20)
    last_name = forms.CharField(max_length = 20)
    class Meta:
        model = User
        fields = [
            "username",
            "email",
            "password1",
            "password2"
        ]

class UpdateMemberForm(forms.ModelForm):
    class Meta:
        model = Member
        fields = [
            "first_name",
            "last_name",
        ]

class UpdateUserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = [
            "username",
            "email",
        ]

# class ChangeUserPasswordForm(PasswordChangeForm):
#     class Meta:
#         model = User
#         fields = "__all__"

class CreateProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = [
            "bio",
            "profile_picture",
            "your_website_url",
            "facebook_url",
            "instagram_url",
            "twitter_url",
            "github_url"
        ]
        
class EditProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = [
            "bio",
            "profile_picture",
            "your_website_url",
            "facebook_url",
            "instagram_url",
            "twitter_url",
            "github_url"
        ]