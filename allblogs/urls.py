from django.urls import path
from allblogs import views

urlpatterns = [
	path("" , views.home_view)
]