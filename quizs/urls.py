from . import views
from django.urls import path
urlpatterns =[
    path('',views.home,name='quiz_name'),
    path('results/',views.results,name='quiz_results'),
]
