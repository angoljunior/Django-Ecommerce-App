from django.shortcuts import render ,redirect
from django.contrib import messages
from cart.cart import Cart
from payments.forms import ShippingForm, PaymentForm 
from payments.models import Order ,OrderItem
from django.contrib.auth.models import User
from payments.models import ShippingAddress
from store.models import Product


# Create your views here.
def payment_success(request):
    return render(request , "payment_success.html" , {})

def checkout(request):
      #Get Cart
    cart  = Cart(request)
    #Get product id from cart
    cart_props = cart.props()
    #Get product total from cart
    cart_total = cart.total()
    #Get product quantities in cart
    quantities = cart.quands

    if request.user.is_authenticated:
      shipping_user = ShippingAddress.objects.get(user__id= request.user.id)

      shipping_form  = ShippingForm(request.POST or None ,instance=shipping_user)  

    else:
        shipping_form  = ShippingForm(request.POST or None)  


    return render(request , "checkout.html" , {"cart_props": cart_props,"cart_total": cart_total , "quantities": quantities ,'shipping_form':shipping_form})


def billing_info(request):
  if request.POST:

      cart  = Cart(request)
      #Get product id from cart
      cart_props = cart.props()
      #Get product total from cart
      cart_total = cart.total()
      #Get product quantities in cart
      quantities = cart.quands

      #Create a session with shipping info
      my_shipping =  request.POST
      request.session['my_shipping'] = my_shipping

      if request.user.is_authenticated:
          #Get Billing Form
          billing_form = PaymentForm()
          return render(request , "billing_info.html" , {"cart_props": cart_props,"cart_total": cart_total , "quantities": quantities ,'shipping_info':request.POST ,"billing_form":billing_form})

      else:
         billing_form = PaymentForm()
         pass
        
      shipping_form = request.POST
      return render(request , "billing_info.html" , {"cart_props": cart_props,"cart_total": cart_total , "quantities": quantities ,'shipping_info':request.POST,"billing_form": billing_form})
  else:
     messages.info(request ,"Acceess Denied")
     return redirect("billing")
  

def process_order(request):
    if request.POST:
        cart  = Cart(request)
        #Get product id from cart
        cart_props = cart.props()
        #Get product total from cart
        cart_total = cart.total()
        #Get product quantities in cart
        quantities = cart.quands
        #Get billing info from previous page
        payment_form = PaymentForm(request.POST or None)
        #Get Shipping info
        # Get Shipping Session Data
        my_shipping = request.session.get('my_shipping')

		# Gather Order Info
        full_name = my_shipping['shipping_full_name']
        email = my_shipping['shipping_email']
		# Create Shipping Address from session info
        shipping_address = f"{my_shipping['shipping_address1']}\n{my_shipping['shipping_address2']}\n{my_shipping['shipping_city']}\n{my_shipping['shipping_state']}\n{my_shipping['shipping_zipcode']}\n{my_shipping['shipping_country']}"
        amount_paid = cart_total

        #Creating an Order for the User
        if request.user.is_authenticated:
			# logged in
            user = request.user
            #Creating Order
            create_order = Order(user=user, full_name=full_name, email=email, shipping_address=shipping_address, amount_paid=amount_paid)
            create_order.save()

            #Add order itmes
            #Get Order ID
            
			# Add order items
			
			# Get the order ID
            order_id = create_order.pk

            #pk = primary key
			
			# Get product Info
            for product in cart_props:
				# Get product ID
                product_id = product.id
				# Get product price
                if product.is_sale:
                    price = product.sale_price
                else:
                    price = product.price

				# Get quantity
                for key,value in quantities().items():
                    if int(key) == product.id:
						# Create order item
                        create_order_item = OrderItem(order_id=order_id, product_id=product_id, user=user, quantity=value, price=price)
                        create_order_item.save()

			# Delete our cart
            for key in list(request.session.keys()):
                if key == "session_key":
					# Delete the key
                    del request.session[key]

            messages.info(request ,"Order Placed")
            return redirect("home")

        else:
            #Not Log In
            create_order = Order(full_name=full_name, email=email, shipping_address=shipping_address, amount_paid=amount_paid)
            create_order.save()

            messages.info(request ,"Order Placed")
            return redirect("home")

    
    else:
        messages.info(request ,"Acceess Denied")
        return redirect("home")



