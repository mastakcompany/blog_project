from django.urls import path
from drf_app.api import PostListCreateAPIView, PostRetrieveUpdateDestroyAPIView, CateroryListCreateAPIView, \
    CategoryRetrieveUpdateDestroyAPIView

app_name = 'drf'

urlpatterns = [
    path('posts/', PostListCreateAPIView.as_view(), name='post-list-create'),
    path('posts/<int:pk>', PostRetrieveUpdateDestroyAPIView.as_view(), name='post-detail'),
    path('categories/', CateroryListCreateAPIView.as_view(), name='category-list-create'),
    path('categories/<int:pk>', CategoryRetrieveUpdateDestroyAPIView.as_view(), name='category-detail'),
]
