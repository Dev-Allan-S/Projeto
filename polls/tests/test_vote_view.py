from django.urls import reverse
from django.test import TestCase
from .factories import Create_question, Create_choice


class VoteViewTest(TestCase):

    def test_question_in_future_return_404(self):
        q = Create_question(question_text='question in future', date_public=2)
        url = reverse('polls:vote', kwargs=({'question_id': q.id}))
        response = self.client.post(url)
        self.assertEqual(response.status_code, 404)

    def test_question_with_invalid_id(self):
        q = Create_question(question_text='question valid', date_public=-2)
        url = reverse('polls:vote', kwargs={'question_id': q.id+1})
        response = self.client.post(url)
        self.assertEqual(response.status_code, 404)

    def test_message_is_displayed_if_click_in_vote_with_choice_no_select(self):
        q = Create_question(question_text='question valid', date_public=-2)
        url = reverse('polls:vote', kwargs={'question_id': q.id})
        response = self.client.post(url)
        self.assertContains(response, 'select an option')
        self.assertEqual(response.status_code, 200)

    def test_vote_is_computed(self):
        q = Create_question(question_text='question_valid', date_public=-2)
        c = Create_choice(question=q, choice_text='yes', vote=1)
        url = reverse('polls:vote', kwargs={'question_id': q.id})
        response = self.client.post(url, {'choice': c.id})
        self.assertEqual(response.status_code, 302)
        self.assertEqual(c.vote, 1)
        c.refresh_from_db()
        self.assertEqual(c.vote, 2)

    def test_redirect_after_vote(self):
        q = Create_question(question_text='question_valid', date_public=-2)
        c = Create_choice(question=q, choice_text='yes', vote=1)
        url = reverse('polls:vote', kwargs={'question_id': q.id})
        response = self.client.post(url, {'choice': c.id})
        response_redirect = reverse('polls:result', kwargs={'question_id': q.id})
        self.assertEqual(response.status_code, 302)
        c.refresh_from_db()
        self.assertEqual(c.vote, 2)
        self.assertRedirects(response, response_redirect)

    def test_send_get_dont_change_votes(self):
        q = Create_question(question_text='question_valid', date_public=-2)
        c = Create_choice(question=q, choice_text='yes', vote=1)
        url = reverse('polls:vote', kwargs={'question_id': q.id})
        response = self.client.get(url, {'choice': c.id})
        self.assertEqual(response.status_code, 200)
        c.refresh_from_db()
        self.assertEqual(c.vote, 1)

    def test_send_vote_any_choice_dont_change_votes(self):
        q = Create_question(question_text='question_valid', date_public=-2)
        c = Create_choice(question=q, choice_text='yes', vote=1)
        url = reverse('polls:vote', kwargs={'question_id': q.id})
        response = self.client.post(url)
        self.assertEqual(response.status_code, 200)
        c.refresh_from_db()
        self.assertEqual(c.vote, 1)

    def test_send_vote_with_invalid_choice_not_is_computed(self):
        q = Create_question(question_text='question_valid', date_public=-2)
        c = Create_choice(question=q, choice_text='yes', vote=1)
        url = reverse('polls:vote', kwargs={'question_id': q.id})
        response = self.client.post(url, {'choice': c.id+1})
        self.assertEqual(response.status_code, 404)
        c.refresh_from_db()
        self.assertEqual(c.vote, 1)

    def test_choice_return_404_if_choice_receive_of_other_choice(self):
        q = Create_question(question_text='question_valid', date_public=-2)
        q2 = Create_question(question_text='question_valid two', date_public=-2)
        c = Create_choice(question=q, choice_text='yes', vote=1)
        Create_choice(question=q2, choice_text='no', vote=1)
        url = reverse('polls:vote', kwargs={'question_id': q2.id})
        response = self.client.post(url, {'choice': c.id})
        self.assertEqual(response.status_code, 404)
