from blog_app.models import Category, Post
from django.contrib.auth.models import User
from users_app.models import Profile


def categories_processor(request):
    return {
        'nav_categories': Category.objects.all()
    }


def avatar_processor(request):
    avatar = None
    if request.user.is_authenticated:
        profile, _ = Profile.objects.get_or_create(user=request.user)
        avatar = profile.avatar
    return {
        'avatar': avatar
    }


def blog_stats_processor(request):
    total_posts = Post.objects.filter(published=True).count()
    total_users = User.objects.all().count()
    return {
        'total_posts': total_posts,
        'total_users': total_users
    }
