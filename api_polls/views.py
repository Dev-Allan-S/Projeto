from polls import serializers
from rest_framework import generics
from polls.models import Question, Choice
from rest_framework.views import APIView
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from django.db.models import F


class QuestionsAPIView(generics.ListAPIView):
    queryset = Question.objects.all()
    serializer_class = serializers.QuestionsSerializer


class QuestionUpdateAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Question.objects.all()
    serializer_class = serializers.QuestionUpdateSerializer


class ChoiceAPIView(generics.ListAPIView):
    queryset = Choice.objects.all()
    serializer_class = serializers.ChoiceSerializer


class QuestionCreateAPIView(generics.ListCreateAPIView):
    queryset = Question.objects.all()
    serializer_class = serializers.QuestionCreateSerializer


class ChoiceCreateAPIView(generics.ListCreateAPIView):
    queryset = Choice.objects.all()
    serializer_class = serializers.ChoiceCreateSerializer


class ChoiceVoteAPIView(APIView):
    def post(self, request, pk):
        choice = get_object_or_404(Choice, pk=pk)
        choice.vote = F('vote') + 1
        choice.save()
        choice.refresh_from_db()
        serializer = serializers.ChoiceVoteSerializer(choice)
        return Response(serializer.data)
