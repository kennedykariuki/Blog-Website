from django.urls import path
from django.contrib.auth import views as auth_views
from members import views

urlpatterns = [
    path("register/", views.register, name="register"),
    path("login/", views.login, name="login"),
    path('logout/', views.logout, name='logout'),
    path("edit_user_details/", views.edit_user_details, name="edit_user_details"),
    # path("password/", auth_views.PasswordChangeView.as_view( template_name= 'change_password.html' ))
    path("change_password/", views.change_password , name = "change_password"),
    path("password_success/", views.password_success, name = "password_success"),
    path("display_profile/<int:pk>/", views.display_profile, name = "display_profile"),
    path("edit_profile/", views.edit_profile, name="edit_profile"),
    path("create_profile/", views.create_profile, name="create_profile")
]