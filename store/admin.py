from django.contrib import admin
from .models import Category , Product ,Profile
from django.contrib.auth.models import User

# Register your models here.
admin.site.register(Category)
admin.site.register(Product)
admin.site.register(Profile)

class ProfileInline(admin.StackedInline):
    model = Profile

class UserAdmin(admin.ModelAdmin):
    model = User
    field = '__all__'
    inlines=  [ProfileInline]

#Unregister the old way
admin.site.unregister(User)

#Register the new way
admin.site.register(User, UserAdmin)

#Always let the User old way come beofre the  new one
