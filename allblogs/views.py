from django.shortcuts import render

def home_view(request):
	context = {
		"title":"Welcome to my blog",
		"description":"This is my personal blog where I share my thoughts and ideas."
	}
	return render(request, "index.html", context)