from django.urls import reverse
import datetime
from django.utils import timezone
from django.test import TestCase
from .. models import Question


class Create_pollViewTest(TestCase):
    def test_template_correct_is_loaded(self):
        response = self.client.get(reverse('polls:create_poll'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'polls/create_poll.html')

    def test_poll_is_create_is_valid(self):
        q = {'question_text': 'question_valid'}
        url = (reverse('polls:create_poll')) # noqa
        response = self.client.post(url, q)
        response_redirect = reverse('polls:index')
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, response_redirect)

    def test_created_poll_empty_is_bloacked(self):
        url = (reverse('polls:create_poll')) # noqa
        response = self.client.post(url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'This field is required')
        self.assertTemplateUsed(response, 'polls/create_poll.html')

    def test_poll_is_computed(self):
        q = {'question_text': 'question_valid'}
        url = (reverse('polls:create_poll')) # noqa
        response = self.client.post(url, q)
        sucessus = Question.objects.filter(question_text="question_valid")
        self.assertEqual(response.status_code, 302)
        self.assertTrue(sucessus, ('question_valid'))
        self.assertEqual(sucessus[0].question_text, 'question_valid')
        self.assertEqual(sucessus.count(), 1)

    def test_date_is_filled_with_date_valid(self):
        recent = timezone.now() - datetime.timedelta(days=1)
        q = {'question_text': 'question_valid'}
        url = (reverse('polls:create_poll')) # noqa
        response = self.client.post(url, q)
        sucessus = Question.objects.filter(question_text="question_valid")
        self.assertEqual(response.status_code, 302)
        self.assertGreaterEqual(sucessus[0].date_public, recent)
