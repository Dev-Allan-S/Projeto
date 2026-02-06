from django.test import TestCase
from ..models import Question
from django.utils import timezone
import datetime


class Questiontest(TestCase):
    def test_question_in_future(self):
        time = timezone.now() + datetime.timedelta(days=1)
        question = Question(date_public=time)
        self.assertIs(question.recent(), False)

    def test_question_in_past(self):
        time = timezone.now() - datetime.timedelta(days=1)
        question = Question(date_public=time)
        self.assertIs(question.recent(), False)

    def test_question_recente(self):
        time = timezone.now() - datetime.timedelta(hours=23, minutes=59, seconds=59)
        question = Question(date_public=time)
        self.assertIs(question.recent(), True)
