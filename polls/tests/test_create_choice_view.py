from django.urls import reverse
from .factories import Create_question
from django.test import TestCase
from ..models import Choice


class Create_choiceViewTest(TestCase):

    def test_if_correct_templated_is_loaded(self):
        q = Create_question(question_text='question', date_public=-1)
        url = reverse('polls:create_choice', args=(q.id,))
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'polls/create_choice.html')

    def test_poll_with_id_invalid(self):
        q = Create_question(question_text='question', date_public=-1)
        url = reverse('polls:create_choice', args=(q.id+1,))
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)

    def test_poll_in_future_return_404(self):
        q = Create_question(question_text='question', date_public=1)
        url = reverse('polls:create_choice', args=(q.id,))
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)

    def test_create_choice_for_poll(self):
        q = Create_question(question_text='question', date_public=-1)
        c = {'choice_text': 'yes'}
        url = reverse('polls:create_choice', args=(q.id,))
        url_redirect = reverse('polls:poll', args=(q.id,))
        response = self.client.post(url, c)
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, url_redirect)

    def test_choice_is_save(self):
        q = Create_question(question_text='question', date_public=-1)
        c = {'choice_text': 'yes'}
        url = reverse('polls:create_choice', args=(q.id,))
        response = self.client.post(url, c)
        choice = Choice.objects.filter(choice_text='yes')
        self.assertEqual(response.status_code, 302)
        self.assertEqual(choice[0].choice_text, 'yes')
        self.assertEqual(choice.count(), 1)
        self.assertEqual(choice[0].question_id, q.id)

    def test_send_choice_empty_is_blocked(self):
        q = Create_question(question_text='question', date_public=-1)
        c = {'choice_text': ''}
        url = reverse('polls:create_choice', args=(q.id,))
        response = self.client.post(url, c)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'This field is required')
        self.assertEqual(Choice.objects.count(), 0)

    def test_choice_get_not_is_save(self):
        q = Create_question(question_text='question', date_public=-1)
        c = {'choice_text': 'yes'}
        url = reverse('polls:create_choice', args=(q.id,))
        response = self.client.get(url, c)
        choice = Choice.objects.all()
        self.assertEqual(response.status_code, 200)
        self.assertEqual(choice.count(), 0)

    def test_send_choice_with_spaces_is_blocked(self):
        q = Create_question(question_text='question', date_public=-1)
        c = {'choice_text': '    '}
        url = reverse('polls:create_choice', args=(q.id,))
        response = self.client.post(url, c)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'This field is required')
        self.assertEqual(Choice.objects.count(), 0)

    def test_send_choice_with_limit_caracters_is_blocked(self):
        q = Create_question(question_text='question', date_public=-1)
        c = {'choice_text': 'a' * 51}
        url = reverse('polls:create_choice', args=(q.id,))
        response = self.client.post(url, c)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Ensure this value has at most 50 characters')
        self.assertEqual(Choice.objects.count(), 0)
