from django.urls import path 
from .views import cart_add ,cart_summary ,cart_delete ,cart_update

urlpatterns = [
            path('summary' , cart_summary , name='cart_summary'),
            path('delete' , cart_delete , name='cart__delete'),
            path('' , cart_add , name='cart__add'),
            path('update/' , cart_update , name='cart_update'),

]
