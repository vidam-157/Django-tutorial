from django.urls import path
from . import views

app_name = 'posts' # designated that the following URLs are under the posts app 

urlpatterns = [
    path('', views.posts_list, name = "list"),
    path('new-post/', views.post_new, name = "new-post"),   # allow logged users to create new posts
    path('<slug:slug>', views.post_page, name = "page"),
    # in <slug:slug> the left side is the path converter and the right side is the parameter recived
]

# We must out new URLs above the slug because otherwise <slug:slug> will catch evrything added before 
# it and assume it as a slug