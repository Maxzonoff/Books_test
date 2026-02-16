from rest_framework import serializers

from .models import *


class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = ["id", "name"]


class PublisherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Publisher
        fields = ["id", "name"]


class BookSerializer(serializers.ModelSerializer):
    author_id = serializers.PrimaryKeyRelatedField(
        source="author",
        queryset=Author.objects.all(),
        write_only=True,
    )
    publisher_id = serializers.PrimaryKeyRelatedField(
        source="publisher",
        queryset=Publisher.objects.all(),
        write_only=True,
    )
    # author = serializers.CharField(source='author.name', read_only=True)
    # author = serializers.CharField()
    # author = AuthorSerializer(read_only=True)
    author = serializers.CharField(read_only=True)
    published_date = serializers.DateField(read_only=True)
    # publisher = PublisherSerializer(read_only=True)
    publisher = serializers.CharField(read_only=True)

    class Meta:
        model = Book
        fields = [
            "id",
            "title",
            "author",
            "author_id",
            "published_date",
            "publisher",
            "publisher_id",
            "is_favorite",
        ]

    def validate_title(self, title):
        if len(title) < 3:
            raise serializers.ValidationError(
                "Длина названия должна быть больше 3 символов"
            )
        if "книга" in title.lower():
            raise serializers.ValidationError("Слишком общее название")
        return title

    def validate(self, attrs):
        author = attrs.get("author")
        if author and author.id == 1:
            raise serializers.ValidationError("Запрещено добавлять книги автора с id=1")
        title_name = attrs.get("title")
        if title_name == "Муму":
            raise serializers.ValidationError("Муму запрещено читать")
        return attrs


class BookDetailSerializer(serializers.ModelSerializer):
    publisher_name = serializers.CharField(
        source="publisher.name",
        read_only=True,
    )

    class Meta:
        model = Book
        fields = ["id", "title", "author", "published_date", "publisher_name"]
