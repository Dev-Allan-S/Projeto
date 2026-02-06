from django.urls import reverse
from django.test import TestCase
from .factories import Create_question, Create_choice


class PollViewTest(TestCase):

    def test_correct_template_is_loaded(self):
        q = Create_question(question_text='question valid', date_public=-1)
        response = self.client.get(reverse('polls:poll', args=(q.id,)))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'polls/poll.html')

    def test_question_in_future_return_404(self):
        q = Create_question(question_text='question in future', date_public=2)
        response = self.client.get(reverse('polls:poll', args=(q.id,)))
        self.assertEqual(response.status_code, 404)

    def test_question_with_invalid_id(self):
        q = Create_question(question_text='question in future', date_public=-2)
        response = self.client.get(reverse('polls:poll', args=(q.id+1,)))
        self.assertEqual(response.status_code, 404)

    def test_question_valid_but_empty(self):
        q = Create_question(question_text='question valid', date_public=-2)
        response = self.client.get(reverse('polls:poll', args=(q.id,)))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'No choice available, please create one clicking')

    def test_question_valid(self):
        q = Create_question(question_text='question valid', date_public=-2)
        c1 = Create_choice(question=q, choice_text='yes', vote=1)
        c2 = Create_choice(question=q, choice_text='no', vote=0)
        response = self.client.get(reverse('polls:poll', args=(q.id,)))
        question = response.context['question']
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'question valid')
        self.assertContains(response, 'yes')
        self.assertContains(response, 'no')
        self.assertQuerySetEqual(question.choice_set.all(), [c1, c2], ordered=False)
