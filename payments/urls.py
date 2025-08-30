from django.urls import path 
from .views import  payment_success ,checkout ,billing_info ,process_order

urlpatterns = [
    
            path('payment_success/' , payment_success, name= 'payment_success'),            
            path('checkout/', checkout, name='checkout'),     
            path('billing/', billing_info, name='billing'),     
            path('process_order/', process_order, name='process_order'),     

]
