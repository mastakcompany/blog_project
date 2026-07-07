from rest_framework import serializers
from blog_app.models import Post


class PostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = ('id', 'title', 'slug', 'content', 'category', 'autor', 'published', 'created_at')
        read_only_fields = ('id', 'published', 'created_at')
