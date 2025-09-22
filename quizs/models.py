from django.db import models

# Create your models here.
class quizresult(models.Model):
    score=models.IntegerField()
    total=models.IntegerField(default=4)
    submitted_at=models.DateTimeField(auto_now_add=True)

    # def __str__(self):
    #     return f"score:{self.score}/{self.total} at {self.submitted_at} "