from django.urls import reverse
from django.test import TestCase
from .factories import Create_question, Create_choice


class ResultView(TestCase):

    def test_template_correct_is_loaded(self):
        q = Create_question(question_text='question valid', date_public=-1)
        response = self.client.get(reverse('polls:result', args=(q.id,)))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'polls/result.html')

    def test_id_invalid_return_404(self):
        q = Create_question(question_text='question valid', date_public=-1)
        response = self.client.get(reverse('polls:result', args=(q.id+1,)))
        self.assertEqual(response.status_code, 404)

    def test_question_in_future_return_404(self):
        q = Create_question(question_text='question in future', date_public=1)
        response = self.client.get(reverse('polls:result', args=(q.id,)))
        self.assertEqual(response.status_code, 404)

    def test_question_with_result(self):
        q = Create_question(question_text='question result', date_public=-1)
        Create_choice(question=q, choice_text='yes', vote=1)
        Create_choice(question=q, choice_text='no', vote=0)
        response = self.client.get(reverse('polls:result', args=(q.id,)))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'question result')
        self.assertContains(response, 'yes')
        self.assertContains(response, 'no')
