from django.urls import reverse
from django.test import TestCase
from .factories import Create_question


class TestIndexView(TestCase):

    def test_correct_template_is_usage(self):
        response = self.client.get(reverse('polls:index'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'polls/index.html')

    def test_no_polls_if_message_is_displayed(self):
        response = self.client.get(reverse('polls:index'))
        self.assertContains(response, 'No polls available, Please Create One')
        self.assertQuerySetEqual(response.context['question'], [])
        self.assertNotContains(response, 'Edit Poll')

    def test_poll_with_poll_in_future_is_hidden(self):
        Create_question(question_text='question in future', date_public=2)
        response = self.client.get(reverse('polls:index'))
        self.assertEqual(response.status_code, 200)
        self.assertQuerySetEqual(response.context['question'], [])
        self.assertContains(response, 'No polls available, Please Create One')

    def test_question_valid_is_displayed(self):
        q = Create_question(question_text='question valid', date_public=-2)
        response = self.client.get(reverse('polls:index'))
        self.assertEqual(response.status_code, 200)
        self.assertQuerySetEqual(response.context['question'], [q])
        self.assertContains(response, 'question valid')

    def test_question_is_displayed_order_by_recent(self):
        q1 = Create_question(question_text='question one', date_public=-2)
        q2 = Create_question(question_text='question two', date_public=-1)
        response = self.client.get(reverse('polls:index'))
        self.assertEqual(response.status_code, 200)
        self.assertQuerySetEqual(response.context['question'], [q2, q1])

    def test_question_valid_is_buttom_edit_is_displayed(self):
        q = Create_question(question_text='question valid', date_public=-2)
        response = self.client.get(reverse('polls:index'))
        self.assertEqual(response.status_code, 200)
        self.assertQuerySetEqual(response.context['question'], [q])
        self.assertContains(response, 'question valid')
        self.assertContains(response, 'Edit Poll')
