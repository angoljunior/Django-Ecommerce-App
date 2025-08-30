from django.shortcuts import render ,redirect ,get_object_or_404
from django.http import JsonResponse
from store.models import Product
from .cart import Cart
from django.contrib import messages


# Create your views here.
def cart_summary(request):
    #Get Cart
    cart  = Cart(request)
    #Get product id from cart
    cart_props = cart.props()
    #Get product total from cart
    cart_total = cart.total()
    #Get product quantities in cart
    quantities = cart.quands
    return render(request , "cart_summary.html" , {"cart_props": cart_props,"cart_total": cart_total , "quantities": quantities})


def cart_add(request):
    #Cart thing
    cart = Cart(request)

    #Checking if request method is post
    if request.POST.get('action') == 'post':
        #Get product id from cart
        product_id = int(request.POST.get('product_id'))
        product_qty = int(request.POST.get('product_qty'))

        product = get_object_or_404(Product , id=product_id)

        #Add product to cart
        cart.add(product=product,quantity=product_qty)

        #Get Cart length
        cart_quantity = cart.__len__()

        # response = JsonResponse({'Product Name: ': product.name})
        response = JsonResponse({'qty': cart_quantity})
        messages.success(request, ("Product Added To Cart..."))
        return response
    
def cart_delete(request):
      #Cart thing
    cart = Cart(request)

    #Checking if request method is post
    if request.POST.get('action') == 'post':
        #Get product id from cart
        product_id = int(request.POST.get('product_id'))

        cart.delete(product= product_id)

        response = JsonResponse({'product': product_id})
        messages.success(request, ("Product Deleted from  Cart..."))
        return response

def cart_update(request):
      #Cart thing
    cart = Cart(request)

    #Checking if request method is post
    if request.POST.get('action') == 'post':
        #Get product id from cart
        product_id = int(request.POST.get('product_id'))
        product_qty = int(request.POST.get('product_qty'))

        cart.update(product= product_id ,quantity=product_qty)

        response = JsonResponse({'qty': product_qty})
        messages.success(request, ("Product Upated  Cart..."))
        return response

