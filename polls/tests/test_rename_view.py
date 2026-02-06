from django.urls import reverse
from django.test import TestCase
from .. models import Question
from .factories import Create_question


class Rename_pollViewTest(TestCase):

    def test_correct_template_is_loaded(self):
        q = Create_question(question_text='question', date_public=-1)
        url = reverse('polls:rename', args=(q.id,))
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'polls/rename_poll.html')

    def test_invalid_id_return_404(self):
        q = Create_question(question_text='question', date_public=-1)
        url = reverse('polls:rename', args=(q.id+1,))
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)

    def test_poll_in_future_return_404(self):
        q = Create_question(question_text='question', date_public=1)
        url = reverse('polls:rename', args=(q.id,))
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)

    def test_rename_poll(self):
        q = Create_question(question_text='question', date_public=-1)
        url = reverse('polls:rename', args=(q.id,))
        response = self.client.post(url, {'question_text': 'new name'})
        self.assertEqual(response.status_code, 302)
        sucessus = Question.objects.filter(question_text="new name")
        self.assertEqual(sucessus[0].question_text, 'new name')
        self.assertEqual(sucessus.count(), 1)
        self.assertEqual(q.id, sucessus[0].id)

    def test_send_rename_empty_is_blocked(self):
        q = Create_question(question_text='question', date_public=-1)
        url = reverse('polls:rename', args=(q.id,))
        response = self.client.post(url, {'question_text': ''})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'This field is required')

    def test_send_rename_short_is_blocked(self):
        q = Create_question(question_text='question', date_public=-1)
        url = reverse('polls:rename', args=(q.id,))
        response = self.client.post(url, {'question_text': 'hi'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Ensure this value has at least 5 characters')
