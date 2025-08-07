from rest_framework import serializers
from .models import Blogs
class BlogsSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Blogs
        fields = '__all__'