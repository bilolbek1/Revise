from django.urls import path
from .views import home, register, loginvi, create_product, edit_product, get_product,\
delete_product, logoutvi, change_password, course_vi


urlpatterns = [
    path('', home, name='home'),
    path('/register', register, name='register'),
    path('/login', loginvi, name='login'),
    path('logout', logoutvi, name='logout'),
    path('/create', create_product, name='create'),
    path('/<int:pk>', get_product, name='read'),
    path('/<int:pk>/edit', edit_product, name='edit'),
    path('/<int:pk>/delete', delete_product, name='delete'),
    path('/password_change', change_password, name='password_change'),
    path('/courses', course_vi, name='courses')

]