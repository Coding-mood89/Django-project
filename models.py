from django.db import models
from django.conf import settings

class Question(models.Model):
    """
    Model representing a question in a course exam.
    """
    course = models.ForeignKey('Course', on_delete=models.CASCADE, default=None)
    question_text = models.CharField(max_length=200)
    grade = models.IntegerField(default=50)

    def __str__(self):
        return self.question_text

    def is_get_score(self, selected_ids):
        """
        Method to check if the submitted choices are correct.
        """
        all_answers = self.choice_set.filter(is_correct=True).count()
        selected_correct = self.choice_set.filter(id__in=selected_ids, is_correct=True).count()
        
        if all_answers == selected_correct and len(selected_ids) == all_answers:
            return self.grade
        return 0

class Choice(models.Model):
    """
    Model representing a choice for a specific question.
    """
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    choice_text = models.CharField(max_length=200)
    is_correct = models.BooleanField(default=False)

    def __str__(self):
        return self.choice_text

class Submission(models.Model):
    """
    Model representing a user's submission for a specific course enrollment.
    """
    enrollment = models.ForeignKey('Enrollment', on_delete=models.CASCADE)
    choices = models.ManyToManyField(Choice)

    def __str__(self):
        return f"Submission by {self.enrollment.user.username} for {self.enrollment.course.title}"