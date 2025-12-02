from django.shortcuts import render
from django.utils import timezone
from .models import Post

def index(request):
    posts = Post.objects.all().order_by('published_date')
    return render(request, 'views_app/index.html' , {'posts': posts})


# API_token: f1e9ef00f1bc8484596b8181460f4cc10b130d9d