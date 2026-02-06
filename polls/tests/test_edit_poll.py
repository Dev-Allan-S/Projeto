from django.urls import reverse
from django.test import TestCase
from .factories import Create_question


class EditPollView(TestCase):

    def test_template_correct_is_loaded(self):
        response = self.client.get(reverse('polls:edit_poll'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'polls/edit_poll.html')

    def test_message_is_displayed_if_not_found_question(self):
        response = self.client.get(reverse('polls:edit_poll'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'not found any edition available')

    def test_question_in_future_not_is_displayed(self):
        Create_question(question_text='question future', date_public=1)
        response = self.client.get(reverse('polls:edit_poll'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'not found any edition available')
        self.assertQuerySetEqual(response.context['question'], [])

    def test_question_is_displayed(self):
        q = Create_question(question_text='question valid', date_public=-1)
        response = self.client.get(reverse('polls:edit_poll'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'question valid')
        self.assertQuerySetEqual(response.context['question'], [q])

    def test_question_is_displayed_order_by_recent(self):
        q1 = Create_question(question_text='question one', date_public=-2)
        q2 = Create_question(question_text='question two', date_public=-1)
        response = self.client.get(reverse('polls:edit_poll'))
        self.assertEqual(response.status_code, 200)
        self.assertQuerySetEqual(response.context['question'], [q2, q1])
