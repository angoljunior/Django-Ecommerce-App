from django.shortcuts import render ,redirect
from store.models import Product ,Category ,Profile
from .forms import ChangePasswordForm ,UserInfoForm
from django.contrib.auth import authenticate ,login ,logout 
from django.contrib.auth.models import User 
from django.contrib import messages 
from django.db.models import Q
from cart.cart import Cart
import json
from payments.forms import ShippingForm
from payments.models import ShippingAddress

# Create your views here.
def home(request):
    products =Product.objects.all()
    return render(request ,'home.html' ,{'products': products})

def login_user(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(username=username,password=password)

        if user is not None:
            login(request ,user) 
            #Check for user's id
            current_user  =Profile.objects.get(user__id = request.user.id)

            #Get saved cart from the user's id
            saved_cart = current_user.old_cart

            if saved_cart:
                #Convert saved cart to python dictionary
                converted_cart = json.loads(saved_cart)

                #Make Cart request
                cart = Cart(request)

                for key,value in converted_cart.items():
                    cart.db_add(product=key, quantity=value)

            messages.success(request ,"Login Successful")
            return redirect('home')
        else:
            messages.info(request ,"Login Failed Try Again")
            return redirect("login")
    else: 
        return render(request ,"navbar.html" ,{})

def register_user(request):
    if request.method == 'POST':
        username  = request.POST['username']
        email     = request.POST['email']
        password  = request.POST['password']
        password2 = request.POST['password2']

        if password == password2:
            if User.objects.filter(email=email).exists():
                messages.info(request ,"Email Exist")
                return redirect('signup')

            elif User.objects.filter(username=username).exists():
                messages.info(request ,"Username Exist")
                return redirect('signup')
            else:
                user = User.objects.create_user(username=username ,email=email ,password =password)
                user.save()
                new_user = authenticate(username=username,email=email , password=password)
                login(request ,new_user) 
                messages.success(request ,"Signup Successful")
                return redirect('home')
                
        else:
            messages.info(request ,'Password is not Matching')
            return redirect('signup')
    else:  
        return render(request ,"signup.html" ,{})

def logout_user(request):
	logout(request)
	messages.success(request, ("You have been logged out...Thanks for stopping by..."))
	return redirect('home')


def categories(request ,cat):
    cat = cat.replace('-' ,'')

    try:
        categories = Category.objects.get(name = cat)
        products   = Product.objects.filter(category = categories)
        messages.success(request ,"Product Not found")
        return render(request , "categories.html" , {'categories': categories , 'products': products})
    
    except:
        messages.info(request ,"Product Not found")
        return redirect('home')
    


def search(request):
    #Checking if request.method  is post
    if request.method == 'POST':

        searched = request.POST["search"]
        
        searched = Product.objects.filter(Q(name__icontains =searched) | Q(description__icontains = searched))

        if not searched:
            messages.success(request ,"Product Not found")
            return render(request , "search.html" ,{})  
        
        else:
            return render(request , "search.html" ,{'searched': searched})  
    else:
        return render(request , "search.html" ,{})  
    
def update_password(request):
    if request.user.is_authenticated:
        current_user =  request.user

        if request.method == 'POST':
            form  = ChangePasswordForm(current_user , request.POST )

            if form.is_valid():
                form.save()
                messages.success(request ,"Your password Has been Updated Successfully")
                login(request ,current_user)
                return redirect('home')
            
            else:
                for error in list(form.errors.values()):
                    messages.error(request, error)
                    return redirect('update_password')
        
        else:
            form = ChangePasswordForm(current_user)
            return render(request ,"update_password.html" ,{"form": form})
            
    else:
        messages.info(request ,"You must login before you change your password")
        return redirect('home')
    

def update_info(request):
    if request.user.is_authenticated:
        #Get current user shipping info
        shipping_user = ShippingAddress.objects.get(user__id= request.user.id)

        shipping_form  = ShippingForm(request.POST or None ,instance=shipping_user)
        #Get current user Profile details
        current_user = Profile.objects.get(user__id = request.user.id)

        form = UserInfoForm(request.POST or None ,instance=current_user)
        #Get users shipping form
       
        if form.is_valid():
            form.save()
            
            #Saving Shipping Form
            shipping_form.save() 
            messages.success(request, "User info updated successfully")
            return redirect('home')
        
        return render(request , 'update_info.html' ,{'form':form ,'shipping_form':shipping_form })
        
        
    else:
        messages.info(request , "YOu need to be authenticated befor you can Update info")
        return redirect('update_info')



    
        
