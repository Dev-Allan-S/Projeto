from django.urls import path
from . import views


urlpatterns = [
    path('v1/questions/', views.QuestionsAPIView.as_view(),),
    path('v1/question/<int:pk>/', views.QuestionUpdateAPIView.as_view(),),
    path('v1/question/create/', views.QuestionCreateAPIView.as_view(),),
    path('v1/question/create/choice/', views.ChoiceCreateAPIView.as_view(),),
    path('v1/choice/<int:pk>/vote/', views.ChoiceVoteAPIView.as_view(),),
]
