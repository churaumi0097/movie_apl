from django.shortcuts import render
from django.views.generic import TemplateView,ListView,DetailView
from .models import Movie

class Home(TemplateView):
    template_name = "home.html"

class List(ListView):
    model = Movie
    template_name = "list.html"
    context_object_name = "movies"

class Detail(DetailView):
    model = Movie
    template_name = "detail.html"
    context_object_name = "movie"