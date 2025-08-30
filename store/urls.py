from django.urls import path 
from .views import home ,login_user ,register_user ,logout_user ,categories ,search ,update_password ,update_info


urlpatterns = [
            path('' , home , name='home'),
            path('login/', login_user, name='login'),
            path('logout/' , logout_user, name='logout'),
            path('Signup/' , register_user, name='signup'),
            path('category/<str:cat>' , categories, name='category'),         
            path('search/' , search, name='search'),         
            path('update_password/' , update_password, name='update_password'),         
            path('update_info/' , update_info, name='update_info'),         
]
