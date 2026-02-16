from django.db import connection
from rest_framework import status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet

from .serializers import *


class BookViewSet(ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    permission_classes = [IsAuthenticated]

    # ДОБАВЛЯЕМ ЭТИ ДВА МЕТОДА:

    @action(detail=True, methods=["get", "post"])
    def mark_as_favorite(self, request, pk=None):
        """
        Пометить одну книгу как избранную
        URL: /api/v1/books/{id}/mark_as_favorite/
        Метод: POST
        """
        try:
            book = self.get_object()
            book.is_favorite = True
            book.save()
            return Response(
                {"status": "favorite set", "book_id": book.id, "title": book.title},
                status=status.HTTP_200_OK,
            )
        except Book.DoesNotExist:
            return Response(
                {"error": "Book not found"}, status=status.HTTP_404_NOT_FOUND
            )

    @action(detail=False, methods=["post"])
    def mark_all_as_favorite(self, request):
        """
        Пометить ВСЕ книги как избранные
        URL: /api/v1/books/mark_all_as_favorite/
        Метод: POST
        """
        try:
            # Получаем все книги и обновляем поле is_favorite
            books_updated = Book.objects.all().update(is_favorite=True)

            return Response(
                {
                    "status": "favorites set",
                    "books_updated": books_updated,
                    "message": f"Marked {books_updated} books as favorite",
                },
                status=status.HTTP_200_OK,
            )

        except Exception as e:
            return Response(
                {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class PublisherViewSet(ModelViewSet):
    queryset = Publisher.objects.all()
    serializer_class = PublisherSerializer
    permission_classes = []


class AuthorViewSet(ModelViewSet):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer
    permission_classes = []


class BookNPlusOneViewSet(ModelViewSet):
    """
    ViewSet для демонстрации N+1 проблемы
    """

    queryset = Book.objects.all()
    serializer_class = BookSerializer
    permission_classes = []

    @action(detail=False, methods=["get"])
    def demonstrate_n_plus_one(self, request):
        """
        Демонстрация N+1 проблемы на примере
        """
        # Подсчет запросов БЕЗ select_related
        from django.db import reset_queries

        reset_queries()

        # Без оптимизации
        books = Book.objects.all()
        book_data = []
        for book in books:
            book_data.append(f"{book.title} - {book.author.name}")

        without_optimization_count = len(connection.queries)

        # С оптимизацией
        reset_queries()

        books_optimized = Book.objects.select_related("author", "publisher").all()
        book_data_optimized = []
        for book in books_optimized:
            book_data_optimized.append(f"{book.title} - {book.author.name}")

        with_optimization_count = len(connection.queries)

        return Response(
            {
                "without_optimization": {
                    "queries_count": without_optimization_count,
                    "books_count": books.count(),
                    "example_data": book_data[:],
                },
                "with_optimization": {
                    "queries_count": with_optimization_count,
                    "books_count": books_optimized.count(),
                    "example_data": book_data_optimized[:],
                },
                "explanation": {
                    "n_plus_one_problem": f"Без select_related: {without_optimization_count} запросов (1 + N, где N={books.count()})",
                    "solution": f"С select_related: {with_optimization_count} запросов (всего 1 запрос!)",
                    "savings": f"Экономия: {without_optimization_count - with_optimization_count} запросов ({((without_optimization_count - with_optimization_count) / without_optimization_count) * 100:.1f}%)",
                },
            }
        )
