from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.contrib.auth.hashers import make_password

# Create your models here.
class User(AbstractUser):
    username = models.CharField(max_length=32, null=True, blank=True)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=11, null=True, blank=True)
        
    created_at = models.DateTimeField(auto_now_add=True) # Creation time
    updated_at = models.DateTimeField(auto_now=True) # Last update time
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']
    
    def save(self, *args, **kwargs):
        if self.password and not self.password.startswith('pbkdf2_sha256$'):
            self.password = make_password(self.password)
        
        super().save(*args, **kwargs)
        
        try:
            if self.cart is None:
                self.cart = Cart.objects.create(user=self)
        except:
            self.cart = Cart.objects.create(user=self)
        self.cart.save()
    
    
class Cart(models.Model):
    user = models.OneToOneField(User, models.CASCADE, related_name='cart')
    
    created_at = models.DateTimeField(auto_now_add=True) # Creation time
    updated_at = models.DateTimeField(auto_now=True) # Last update time
    
    def clean(self):
        return super().clean()
    
    def save(self, *args, **kwargs):
        self.full_clean()
        return super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.user} cart"



class CartItem(models.Model):
    item = models.ForeignKey('base.Ring', models.CASCADE)
    cart = models.ForeignKey(Cart, models.CASCADE, related_name='items')
    
    size = models.PositiveIntegerField()
    quantity = models.PositiveIntegerField()
    
    created_at = models.DateTimeField(auto_now_add=True) # Creation time
    updated_at = models.DateTimeField(auto_now=True) # Last update time
    
    def clean(self):
        super().clean()
        if (
            self.cart_id
            and self.item_id
            and CartItem.objects.filter(
                cart=self.cart,
                item=self.item,
                size=self.size,
            ).exclude(pk=self.pk).exists()
        ):
            raise ValidationError({
                "size": "This ring with this size already exists in the cart."
            })
        
        condition_1 = str(self.size) in self.item.sizes
        if condition_1: # If there is str(self.size) in self.item.sizes so self.item.sizes[str(self.size)] itself doesn't raise an error
        
            condition_2 = self.item.sizes[str(self.size)] > 0
            if condition_2:
                
                condition_3 = self.quantity > 0
                if condition_3:
                    
                    condition_4 = self.quantity <= self.item.sizes[str(self.size)]
                    if condition_4:
                        
                        return True
                    
                    else:
                        raise ValidationError({
                            'quantity': f'The value of quantity is more than the stock. stock: {self.item.sizes[str(self.size)]} - ring: {self.item}'
                            })
                else:
                    raise ValidationError({
                        'quantity': 'The value of quantity is invalid.'
                        })
            else:
                raise ValidationError({
                    'size': f'Size {self.size} is not available for ring: {self.item} .'
                    })
        
        else:
            raise ValidationError({
                'size': f'There is no size {self.size} for ring: {self.item} .'
                })
            
    def save(self, *args, **kwargs):
        self.full_clean()
        return super().save(*args, **kwargs)
        
    def __str__(self):
        return f'{self.quantity}× {self.item} - size: {self.size}'
    
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["cart", "item", "size"],
                name="unique_item_size_per_cart",
            )
        ]