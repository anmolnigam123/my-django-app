from django.shortcuts import render
from rest_framework import viewsets
from .models import Blogs
from .Serializers import BlogsSerializer

# Create your views here.
class BlogsViewSet(viewsets.ModelViewSet):
    queryset = Blogs.objects.all()
    serializer_class = BlogsSerializer