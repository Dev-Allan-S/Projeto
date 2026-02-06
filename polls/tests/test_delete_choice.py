from django.urls import reverse
from django.test import TestCase
from .. models import Question, Choice
from .factories import Create_question, Create_choice


class Delete_ChoiceViewTest(TestCase):
    def test_template_correct_is_loaded(self):
        q = Create_question(question_text='question', date_public=-1)
        c = Create_choice(question=q, choice_text='yes', vote=1)
        url = reverse('polls:delete_choice', args=(q.id, c.id,))
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'polls/delete_choice.html')

    def test_question_did_not_exist_return_404(self):
        q = Create_question(question_text='question', date_public=-1)
        c = Create_choice(question=q, choice_text='yes', vote=1)
        url = reverse('polls:delete_choice', args=(q.id+1, c.id,))
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)

    def test_choice_did_not_exist_return_404(self):
        q = Create_question(question_text='question', date_public=-1)
        c = Create_choice(question=q, choice_text='yes', vote=1)
        url = reverse('polls:delete_choice', args=(q.id, c.id+1,))
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)

    def test_question_in_future_return_404(self):
        q = Create_question(question_text='question', date_public=1)
        c = Create_choice(question=q, choice_text='yes', vote=1)
        url = reverse('polls:delete_choice', args=(q.id, c.id,))
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)

    def test_choice_belong_other_question(self):
        q = Create_question(question_text='question', date_public=-1)
        q2 = Create_question(question_text='question', date_public=-1)
        c = Create_choice(question=q, choice_text='yes', vote=1)
        url = reverse('polls:delete_choice', args=(q2.id, c.id,))
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)

    def test_choice_is_deleted(self):
        q = Create_question(question_text='question', date_public=-1)
        c = Create_choice(question=q, choice_text='yes i am here', vote=1)
        check_status = self.client.get(reverse('polls:edit_choice', args=(q.id,)))
        self.assertContains(check_status, 'yes i am here')
        url = reverse('polls:delete_choice', args=(q.id, c.id,))
        response = self.client.post(url)
        success = Choice.objects.all()
        url_redirect = reverse('polls:edit_choice', args=(q.id,))
        url_final = self.client.get(url_redirect)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(success.count(), 0)
        self.assertRedirects(response, url_redirect)
        self.assertNotContains(url_final, 'yes i am here')

    def test_choice_is_deleted_other_not_affected(self):
        q = Create_question(question_text='question', date_public=-1)
        c = Create_choice(question=q, choice_text='yes', vote=1)
        c1 = Create_choice(question=q, choice_text="I wasnot deleted, Iam still here", vote=1) # noqa
        url = reverse('polls:delete_choice', args=(q.id, c.id,))
        response = self.client.post(url)
        success = Choice.objects.all()
        url_redirect = reverse('polls:edit_choice', args=(q.id,))
        url_final = self.client.get(url_redirect)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(success.count(), 1)
        self.assertContains(url_final, "I wasnot deleted, Iam still here")
        c1.refresh_from_db()
        self.assertEqual(c1.vote, 1)
        self.assertEqual(success[0].question_id, q.id)

    def test_get_does_not_apply_delete(self):
        q = Create_question(question_text='question', date_public=-1)
        c = Create_choice(question=q, choice_text='I am still here', vote=1)
        url = reverse('polls:delete_choice', args=(q.id, c.id,))
        response = self.client.get(url)
        not_success = Choice.objects.all()
        self.assertEqual(response.status_code, 200)
        self.assertEqual(not_success[0].choice_text, 'I am still here')

    def test_question_not_is_delete_after_apply_delete_of_choice(self):
        q = Create_question(question_text='question', date_public=-1)
        c = Create_choice(question=q, choice_text='yes', vote=1)
        url = reverse('polls:delete_choice', args=(q.id, c.id,))
        response = self.client.post(url)
        not_success = Question.objects.all()
        self.assertEqual(response.status_code, 302)
        self.assertEqual(not_success[0].id, q.id)
