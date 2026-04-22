from django import template
from ..models import Post

register = template.Library()


@register.inclusion_tag('blog/recent_posts.html')
def recent_posts(count=5):
    posts = Post.objects.filter(status='published').order_by('-created_at')[:count]
    return {'recent_posts': posts}