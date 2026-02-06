from django.urls import reverse
from django.test import TestCase
from .. models import Choice
from .factories import Create_question, Create_choice


class Rename_ChoiceViewTest(TestCase):

    def test_templated_correct_is_loaded(self):
        q = Create_question(question_text='question', date_public=-1)
        c = Create_choice(question=q, choice_text='yes, i am visible', vote=1)
        url = reverse('polls:rename_choice', args=(q.id, c.id,))
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'polls/rename_choice.html')

    def test_poll_in_future_return_404(self):
        q = Create_question(question_text='question', date_public=1)
        c = Create_choice(question=q, choice_text='yes, i am visible', vote=1)
        url = reverse('polls:rename_choice', args=(q.id, c.id,))
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)

    def test_poll_with_icorrect_id_return_404(self):
        q = Create_question(question_text='question', date_public=-1)
        c = Create_choice(question=q, choice_text='yes, i am visible', vote=-1)
        url = reverse('polls:rename_choice', args=(q.id+1, c.id,))
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)

    def test_choice_with_icorrect_id_return_404(self):
        q = Create_question(question_text='question', date_public=-1)
        c = Create_choice(question=q, choice_text='yes, i am visible', vote=-1)
        url = reverse('polls:rename_choice', args=(q.id, c.id+1,))
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)

    def test_rename_choice_diferent_question_return_404(self):
        q1 = Create_question(question_text='question', date_public=-1)
        q2 = Create_question(question_text='question', date_public=-1)
        c2 = Create_choice(question=q2, choice_text='question 2 ', vote=0)
        url = reverse('polls:rename_choice', args=(q1.id, c2.id,))
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)

    def test_rename_choice_with_sucessus(self):
        q = Create_question(question_text='question', date_public=-1)
        c = Create_choice(question=q, choice_text='yes, i am visible', vote=1)
        url = reverse('polls:rename_choice', args=(q.id, c.id,))
        response = self.client.post(url, {'choice_text': 'my new name'})
        url_redirect = reverse('polls:edit_choice', args=(q.id,))
        self.assertEqual(response.status_code, 302)
        sucessus = Choice.objects.filter(choice_text='my new name')
        self.assertRedirects(response, url_redirect)
        self.assertEqual(sucessus[0].choice_text, 'my new name')
        self.assertEqual(sucessus.count(), 1)
        self.assertEqual(sucessus[0].id, c.id)
        self.assertEqual(sucessus[0].question_id, q.id)
        self.assertEqual(sucessus[0].vote, 1)

    def test_rename_choice_with_empty_is_blocked(self):
        q = Create_question(question_text='question', date_public=-1)
        c = Create_choice(question=q, choice_text='', vote=1)
        url = reverse('polls:rename_choice', args=(q.id, c.id,))
        response = self.client.post(url, {'choice_text': ''})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'This field is required.')

    def test_rename_choice_with_one_character_is_blocked(self):
        q = Create_question(question_text='question', date_public=-1)
        c = Create_choice(question=q, choice_text='', vote=1)
        url = reverse('polls:rename_choice', args=(q.id, c.id,))
        response = self.client.post(url, {'choice_text': 'Y'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Ensure this value has at least 2 characters')

    def test_old_value_no_is_changed_if_rename_is_invalid(self):
        q = Create_question(question_text='question', date_public=-1)
        c = Create_choice(question=q, choice_text='yes', vote=1)
        url = reverse('polls:rename_choice', args=(q.id, c.id,))
        response = self.client.post(url, {'choice_text': 'Y'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Ensure this value has at least 2 characters')
        final_url = self.client.get(reverse('polls:edit_choice', args=(q.id,)))
        self.assertContains(final_url, 'yes')
        db = Choice.objects.filter(choice_text='yes')
        self.assertEqual(db[0].choice_text, 'yes')
        self.assertEqual(db[0].question_id, q.id)
        self.assertEqual(db[0].id, c.id)

    def test_choice_value_is_filled_with_old_value(self):
        q = Create_question(question_text='question', date_public=-1)
        c = Create_choice(question=q, choice_text='i am visible', vote=1)
        url = reverse('polls:rename_choice', args=(q.id, c.id,))
        response = self.client.get(url)
        self.assertContains(response, 'i am visible')

    def test_get_no_change_the_db(self):
        q = Create_question(question_text='question', date_public=-1)
        c = Create_choice(question=q, choice_text='i am visible', vote=1)
        url = reverse('polls:rename_choice', args=(q.id, c.id,))
        response = self.client.get(url, {'choice_text': "it shouldn't work"})
        self.assertContains(response, 'i am visible')
        not_succesus = Choice.objects.all()
        self.assertEqual(not_succesus[0].choice_text, 'i am visible')

    def test_invalid_not_redirect(self):
        q = Create_question(question_text='question', date_public=-1)
        c = Create_choice(question=q, choice_text='i am visible', vote=1)
        url = reverse('polls:rename_choice', args=(q.id, c.id,))
        response = self.client.post(url, {'choice_text': "i"})
        self.assertEqual(response.status_code, 200)

    def test_template_field_is_loaded_after_error(self):
        q = Create_question(question_text='question', date_public=-1)
        c = Create_choice(question=q, choice_text='i am visible', vote=1)
        url = reverse('polls:rename_choice', args=(q.id, c.id,))
        response = self.client.post(url, {'choice_text': "i"})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Choice text')

    def test_form_block_space_empty(self):
        q = Create_question(question_text='question', date_public=-1)
        c = Create_choice(question=q, choice_text='i am visible', vote=1)
        url = reverse('polls:rename_choice', args=(q.id, c.id,))
        response = self.client.post(url, {'choice_text': "    "})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'This field is required')

    def test_blocks_when_it_exceeds_the_maximum_limit(self):
        q = Create_question(question_text='question', date_public=-1)
        c = Create_choice(question=q, choice_text='i am visible', vote=1)
        url = reverse('polls:rename_choice', args=(q.id, c.id,))
        response = self.client.post(url, {'choice_text': "a"*51})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Ensure this value has at most 50 characters')
