from django.urls import reverse
from django.test import TestCase
from .factories import Create_question, Create_choice


class Edit_choiceViewTest(TestCase):

    def test_templated_correct_is_loaded(self):
        q = Create_question(question_text='question', date_public=-1)
        response = self.client.get(reverse('polls:edit_choice', args=(q.id,)))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'polls/edit_choice.html')

    def test_id_incorrect_return_404(self):
        q = Create_question(question_text='question', date_public=-1)
        response = self.client.get(reverse('polls:edit_choice', args=(q.id+1,)))
        self.assertEqual(response.status_code, 404)

    def test_poll_in_future_return_404(self):
        q = Create_question(question_text='question', date_public=1)
        response = self.client.get(reverse('polls:edit_choice', args=(q.id,)))
        self.assertEqual(response.status_code, 404)

    def test_poll_without_choice_return_correct_message(self):
        q = Create_question(question_text='question', date_public=-1)
        response = self.client.get(reverse('polls:edit_choice', args=(q.id,)))
        self.assertContains(response, 'No choice found for edition, please create one')

    def test_poll_choice_is_displayed_for_edit(self):
        q = Create_question(question_text='question', date_public=-1)
        Create_choice(question=q, choice_text='yes, i am visible', vote=1)
        response = self.client.get(reverse('polls:edit_choice', args=(q.id,)))
        self.assertContains(response, 'yes, i am visible')

    def test_choice_other_question_not_is_displayed_for_edit(self):
        q = Create_question(question_text='question', date_public=-1)
        Create_choice(question=q, choice_text='yes, i am visible', vote=1)
        q2 = Create_question(question_text='question', date_public=-1)
        Create_choice(question=q2, choice_text='no, i am not visible', vote=1)
        response = self.client.get(reverse('polls:edit_choice', args=(q.id,)))
        self.assertContains(response, 'yes, i am visible')
        self.assertNotContains(response, 'no, i am not visible')
