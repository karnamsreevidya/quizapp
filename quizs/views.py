from django.shortcuts import render
import requests
from . models import quizresult
def home(request):
    from django.shortcuts import render

def home(request):
    # List of questions with their options
    
    return render(request, 'base.html')
def results(request):
    if request.method=="POST":
        answer1=request.POST.get("q1")
        answer2=request.POST.get("q2")
        answer3=request.POST.get("q3")
        answer4=request.POST.get("q4")
        score=0
        if answer1=="C":
            score+=1
        if answer2=="B":
            score+=1
        if answer3=="B":
            score+=1
        if answer4=="B":
            score+=1

        quizresult.objects.create(score=score) 
        context={
            "score":score,
            "total":4
        }
        return render(request,'results.html',context)
    return render(request,'results.html')
    

