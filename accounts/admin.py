from django.contrib import admin
from django.apps import apps
from .models import User, Cart, CartItem

# Register your models here.
class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 0


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    inlines = [CartItemInline]
    

class CartInline(admin.TabularInline):
    model = Cart
    extra = 0


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    inlines = [CartInline]


admin.site.register(CartItem)



# for m in apps.get_app_config("accounts").get_models():
#     admin.site.register(m)