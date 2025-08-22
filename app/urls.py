from django.urls import path
from . import views

urlpatterns = [
    path("",views.Home.as_view(),name = "home"),
    path("list/",views.List.as_view(),name = "list"),
    path("detail/<int:pk>/",views.Detail.as_view(),name = "detail")
]