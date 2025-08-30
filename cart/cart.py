from store.models import Product ,Profile

class Cart():
    def __init__(self ,request):
        self.session = request.session

        # GEt request
        self.request  = request

        cart = self.session.get('session_key')

        #lookup cart if available 
        if not cart:
            cart = self.session['session_key'] = {}
        
        #Make cart available on every page
        self.cart = cart


    def add(self, product ,quantity):
        product_id =  str(product.id)
        product_qty =  str(quantity)

        if product_id in self.cart:
            pass
        else:
            self.cart[product_id] = int(product_qty)

        #Save session
        self.session.modified = True

        #Dealing wit user authentication
        if self.request.user.is_authenticated:
            #get current_usrs id =
            current_user = Profile.objects.filter(user__id = self.request.user.id)

            #Convert old cart to string
            carty = str(self.cart)

            #COnver {'3':2 ,'2':1} to {"3":2 ,"2":1}
            carty = carty.replace("\'","\"")

            #Update converted cart
            current_user.update(old_cart =str(carty))

        
    def db_add(self, product, quantity):
        product_id = str(product)
        product_qty = str(quantity)
		# Logic
        if product_id in self.cart:
            pass
        else:
			#self.cart[product_id] = {'price': str(product.price)}
            self.cart[product_id] = int(product_qty)

        self.session.modified = True

		# Deal with logged in user
        if self.request.user.is_authenticated:
			# Get the current user profile
            current_user = Profile.objects.filter(user__id=self.request.user.id)
			# Convert {'3':1, '2':4} to {"3":1, "2":4}
            carty = str(self.cart)
            carty = carty.replace("\'", "\"")
			# Save carty to the Profile Model
            current_user.update(old_cart=str(carty))


    def __len__(self):
        #return length in Cart
        return  len(self.cart)
    
    def props(self):
        product_ids = self.cart.keys()

        products = Product.objects.filter(id__in=product_ids)

        #Return products lookup in databse
        return products
    
    def delete(self ,product):
        #In the form of stings sotred in the cart
        {'3': 2 ,'1': 3}
        product_id = str(product)

        #Delete fromdictionary /Cart
        if product_id in self.cart:
            del self.cart[product_id]

        #Save session after modification
        self.session.modified = True
    
    def update(self,product ,quantity):
        #In the form of stings sotred in the cart
        {'3': 2 ,'1': 3}
        product_id = str(product)

        product_qty =  int(quantity)

        ourcart = self.cart

        ourcart[product_id] = product_qty
        #Update Cart
        self.session.modified = True

        thing = self.cart 
        return thing

    def total(self):
        product_ids = self.cart.keys()

        products = Product.objects.filter(id__in=product_ids)

        quantities = self.cart

        total = 0

        for key,value in quantities.items():
        #Convert key string to integer
            key = int(key)
            for product in products:
                if product.id == key:
                    total = total + (product.price * value)
        
        return total
    

    def quands(self):
        quantities = self.cart
        #return quantitties
        return quantities

        