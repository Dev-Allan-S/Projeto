from django.db import models
from django.utils import timezone
import datetime
from django.core.validators import MinLengthValidator, MaxLengthValidator


class Question(models.Model):
    question_text = models.CharField(validators=[MaxLengthValidator(50), MinLengthValidator(5)]) # noqa
    date_public = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.question_text

    def recent(self):
        now = timezone.now()
        return now - datetime.timedelta(days=1) <= self.date_public <= now


class Choice(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    choice_text = models.CharField(validators=[MaxLengthValidator(50),  MinLengthValidator(2)],) # noqa
    vote = models.IntegerField(default=0)

    def __str__(self):
        return self.choice_text
