from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from Tweet.forms import TweetForm
from Tweet.models import Tweet

def home(request):
    return render(request, 'base.html')

def tweet(request):
    tweets = TweetForm(request.POST or None, request.FILES or None)
    if tweets.is_valid():
        tweets = tweets.cleaned_data.get('content')
        Tweet.objects.create(content=tweets)
    context = {'tweets': tweets}
    return render(request, 'Tweet.html', context)
