from django.urls import path
from .views import post_list, post_detail, CreateUpdatePost, RegisterApiView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView, TokenVerifyView


urlpatterns = [
    path("posts", post_list, name='posts'),
    path("post_detail/<int:pk>", post_detail, name="post_detail"),
    path("create_update", CreateUpdatePost.as_view(), name="create_update"),
    path("api/token", TokenObtainPairView.as_view(), name="obtain_tokens"),
    path("api/token/refresh", TokenRefreshView.as_view(), name="refresh_access"),
    path("api/token/verify", TokenVerifyView.as_view(), name="token_verify"),
    path("api/register", RegisterApiView.as_view(), name="register_api")
]