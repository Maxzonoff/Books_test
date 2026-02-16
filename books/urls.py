from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .auth_views import RegisterView
from .views import *
from django.urls import path, include

router = DefaultRouter()

router.register("books", BookViewSet)
router.register("authors", AuthorViewSet)
router.register("publishers", PublisherViewSet)
router.register("books-nplusone", BookNPlusOneViewSet, basename="books-nplusone")



urlpatterns = [
    path("auth/register/", RegisterView.as_view(), name="register"),
    path("auth/login/", TokenObtainPairView.as_view(), name="login"),
    path("auth/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("", include(router.urls)),
]

# {
#   "username": "max",
#   "email": "max@mail.com",
#   "password": "1234"
# }
# {
#     "refresh": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3MDYyMzE3MywiaWF0IjoxNzcwNTM2NzczLCJqdGkiOiJlNjFiN2IwZDVmYjY0MmQ1OWU2NzExMzkwNzc1ODBmZCIsInVzZXJfaWQiOiIyIn0.kzDFZcfEIlovQkgJkjAsIm1bhtOIEAO6vgy5myrg0Cc",
#     "access": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzcwNTM4NTczLCJpYXQiOjE3NzA1MzY3NzMsImp0aSI6IjUxNWU0NDc4MjE2YjRjNGI5OGI0MzJjZDkyZTNjYTcwIiwidXNlcl9pZCI6IjIifQ.dUGJVdgr7Q7AcLjIq6g2AX78B_jBK7uZkNzeC1jUW_w"
# }