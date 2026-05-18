from django.shortcuts import render, redirect
from .models import Post
from django.contrib.auth.decorators import login_required
from . import forms

# Create your views here.

def posts_list(request):
    posts = Post.objects.all().order_by('-date') # re-order posts (newest first thats why '-')
    return render(request, 'posts/posts_list.html', {'posts':posts})
            # we added the extra param to our render call

            # Here we bring in the post model and getting all of the posts then we're passing
            # that data onto our template so we can use that in our post_list.html template

def post_page(request, slug):
    post = Post.objects.get(slug=slug) # gets one posts that matches the slug we're reciving from the function
    return render(request, 'posts/post_page.html', {'post':post})

# this checks whether the user is logged in to access this view or else ridirect to the "/users/login/" URL
@login_required(login_url="/users/login/")
def post_new(request):

    if request.method == "POST":
        form = forms.CreatePost(request.POST, request.FILES)

        if form.is_valid():
            # save with user
            newpost = form.save(commit=False)
            newpost.author = request.user  # beacuse the request has the user that logged in
            newpost.save()
            return redirect('posts:list')
    else:
        form = forms.CreatePost() # empty form created
    return render(request, 'posts/post_new.html', {'form':form})
    # the created form is sent on to the template