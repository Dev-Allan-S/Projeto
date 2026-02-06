from django.urls import path
from . import views

app_name = "polls"

urlpatterns = [
    path('', views.Index, name="index"),  # Index

    path('create_poll', views.Create_poll, name='create_poll'),  # Create poll

    path('poll/<int:question_id>/', views.Poll, name='poll'),  # Poll Home

    path('create_choice/<int:question_id>/', views.Create_choice, name='create_choice'), # noqa  # Create Choice

    path('vote/<int:question_id>/', views.Vote, name='vote'),  # Vote

    path('result/<int:question_id>/', views.Result, name='result'),  # Result

    path('edit_poll', views.Edit_poll, name='edit_poll'),  # Edit Poll

    path('rename/<int:question_id>/', views.Rename_poll, name='rename'),  # Rename Poll

    path('delete/<int:question_id>/', views.Delete_poll, name='delete'),  # Delete Poll

    path('edit_choice/<int:question_id>/', views.Edit_choice, name='edit_choice'), # noqa # Edit Choice 

    path('rename_choice/<int:question_id>/<int:choice_id>/', views.Rename_choice, name='rename_choice'), # noqa # Rename Choice

    path('delete_choice/<int:question_id>/<int:choice_id>/', views.delete_choice, name='delete_choice'), # noqa # Delete Choice

]
