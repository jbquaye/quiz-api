from datetime import timedelta

from django.utils import timezone
from rest_framework import status
from rest_framework.test import APITestCase

from users.models import User
from .models import Answer, Question, Quiz, QuizAttempt


class QuizRulesTests(APITestCase):

    def setUp(self):
        # Runs before EVERY test and builds a small pretend school.
        self.student = User.objects.create_user(
            username="student1", password="pass12345", role="student"
        )
        self.educator = User.objects.create_user(
            username="educator1", password="pass12345", role="educator"
        )
        self.quiz = Quiz.objects.create(
            title="Math Quiz",
            creator=self.educator,
            duration_minutes=10,
        )
        self.question = Question.objects.create(quiz=self.quiz, text="2+2?")
        self.wrong = Answer.objects.create(
            question=self.question, text="3", is_correct=False
        )
        self.right = Answer.objects.create(
            question=self.question, text="4", is_correct=True
        )

    def test_student_can_start_quiz(self):
        self.client.force_authenticate(user=self.student)
        response = self.client.post(f"/api/quizzes/{self.quiz.id}/start/")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_educator_cannot_start_quiz(self):
        self.client.force_authenticate(user=self.educator)
        response = self.client.post(f"/api/quizzes/{self.quiz.id}/start/")
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def _body(self):
        return {"answers": [
            {"question": self.question.id, "selected_answer": self.right.id}
        ]}

    def test_cannot_submit_without_starting(self):
        self.client.force_authenticate(user=self.student)
        r = self.client.post(
            f"/api/quizzes/{self.quiz.id}/submit/", self._body(), format="json"
        )
        self.assertEqual(r.status_code, status.HTTP_400_BAD_REQUEST)

    def test_cannot_submit_twice(self):
        self.client.force_authenticate(user=self.student)
        self.client.post(f"/api/quizzes/{self.quiz.id}/start/")
        first = self.client.post(
            f"/api/quizzes/{self.quiz.id}/submit/", self._body(), format="json"
        )
        second = self.client.post(
            f"/api/quizzes/{self.quiz.id}/submit/", self._body(), format="json"
        )
        self.assertEqual(first.status_code, status.HTTP_200_OK)
        self.assertEqual(first.data["score"], 1)
        self.assertEqual(second.status_code, status.HTTP_400_BAD_REQUEST)

    def test_empty_answers_are_rejected(self):
        self.client.force_authenticate(user=self.student)
        self.client.post(f"/api/quizzes/{self.quiz.id}/start/")
        r = self.client.post(
            f"/api/quizzes/{self.quiz.id}/submit/", {"answers": []}, format="json"
        )
        self.assertEqual(r.status_code, status.HTTP_400_BAD_REQUEST)

    def test_late_submission_is_rejected(self):
        QuizAttempt.objects.create(
            student=self.student,
            quiz=self.quiz,
            started_at=timezone.now() - timedelta(minutes=11),
        )
        self.client.force_authenticate(user=self.student)
        r = self.client.post(
            f"/api/quizzes/{self.quiz.id}/submit/", self._body(), format="json"
        )
        self.assertEqual(r.status_code, status.HTTP_403_FORBIDDEN)

    def test_student_cannot_see_correct_answers(self):
        self.client.force_authenticate(user=self.student)
        r = self.client.get(f"/api/quizzes/{self.quiz.id}/")
        self.assertEqual(r.status_code, status.HTTP_200_OK)
        answer = r.data["questions"][0]["answers"][0]
        self.assertNotIn("is_correct", answer)

    def test_educator_cannot_see_attempt_history(self):
        self.client.force_authenticate(user=self.educator)
        r = self.client.get("/api/attempts/")
        self.assertEqual(r.status_code, status.HTTP_403_FORBIDDEN)

    