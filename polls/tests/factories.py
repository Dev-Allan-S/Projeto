from ..models import Question, Choice
from django.utils import timezone
import datetime


def Create_question(question_text, date_public):
    date_public = timezone.now() + datetime.timedelta(days=date_public)
    return Question.objects.create(question_text=question_text, date_public=date_public)


def Create_choice(question, choice_text, vote):
    return Choice.objects.create(question=question, choice_text=choice_text, vote=vote)
