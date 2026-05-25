from rest_framework import serializers
from .models import Author, Book

class AuthorSerializer(serializers.ModelSerializer):
    first_name = serializers.CharField(allow_blank=False, trim_whitespace=True)
    last_name = serializers.CharField(allow_blank=False, trim_whitespace=True)

    class Meta:
        model = Author
        fields = ['id', 'first_name', 'last_name']

class BookSerializer(serializers.ModelSerializer):
    title = serializers.CharField(allow_blank=False, trim_whitespace=True)
    authorId = serializers.PrimaryKeyRelatedField(
        source='author', 
        queryset=Author.objects.all(),
        write_only=True
    )
    author = AuthorSerializer(read_only=True)

    class Meta:
        model = Book
        fields = ['id', 'title', 'year', 'authorId', 'author']

    def validate_year(self, value):
        if value < 0:
            raise serializers.ValidationError()
        return value

    def to_representation(self, instance):
        ret = super().to_representation(instance)
        ret.pop('authorId', None)
        return ret