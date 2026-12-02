from turtle import title

from django.shortcuts import render

from allblogs.models import Blogs

def home_view(request):
	
	blogs = Blogs.objects.all()
	return render(request, "allblogs/index.html", {
		"blog":blogs
	})