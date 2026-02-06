from django.urls import reverse
from django.test import TestCase
from ..models import Question
from .factories import Create_question


class DeleteViewTest(TestCase):

    def test_correct_template_is_loaded(self):
        q = Create_question(question_text='question', date_public=-1)
        url = reverse('polls:delete', args=(q.id,))
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'polls/delete_poll.html')

    def test_if_question_in_future_return_404(self):
        q = Create_question(question_text='question', date_public=1)
        url = reverse('polls:delete', args=(q.id,))
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)

    def test_incorrect_id_return_404(self):
        q = Create_question(question_text='question', date_public=-1)
        url = reverse('polls:delete', args=(q.id+1,))
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)

    def test_success_redirect(self):
        q = Create_question(question_text='question', date_public=-1)
        url = reverse('polls:delete', args=(q.id,))
        response = self.client.post(url)
        url_response = reverse('polls:edit_poll')
        question = Question.objects.filter(question_text='question')
        self.assertRedirects(response, url_response)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(question.count(), 0)

    def test_success_delete(self):
        q = Create_question(question_text='question', date_public=-1)
        question = Question.objects.all()
        self.assertEqual(question.count(), 1)
        url = reverse('polls:delete', args=(q.id,))
        response = self.client.post(url)
        self.assertEqual(response.status_code, 302)
        question_update = Question.objects.all()
        self.assertEqual(question_update.count(), 0)

    def test_get_dont_delete(self):
        q = Create_question(question_text='question', date_public=-1)
        question = Question.objects.all()
        self.assertEqual(question.count(), 1)
        url = reverse('polls:delete', args=(q.id,))
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        question_update = Question.objects.all()
        self.assertEqual(question_update.count(), 1)
