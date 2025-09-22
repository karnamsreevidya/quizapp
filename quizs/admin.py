from django.contrib import admin
from . models import quizresult
# Register your models here.
@admin.register(quizresult)
class QuizScoreAdmin(admin.ModelAdmin):
    list_display=('id','score','total','submitted_at')