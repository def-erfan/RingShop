from django.db import models

# Create your models here.
class Ring(models.Model):
    title = models.CharField(max_length=32, unique=True)
    details = models.TextField(max_length=512, null=True, blank=True)
    material = models.ForeignKey('Material', models.SET_NULL, null=True, related_name='rings')
    sizes = models.JSONField(default=dict, null=True, blank=True) # To have the quantity of each Ring size, e.g. {"7"(str): 5(int)}
    mass = models.JSONField(default=dict, null=True, blank=True) # To have the mass of each Ring size, e.g. {"7"(str): 5(int)}
    
    is_enable = models.BooleanField() # To enable or disable the product
    
    # Fields to have more flexible prices
    extra_money = models.PositiveIntegerField(null=True, blank=True) # To be added to (mass * metal price)
    static_price = models.PositiveIntegerField(null=True, blank=True) # A price independent of other factors
    
    cover_image = models.ImageField(upload_to='ring/covers/', null=True, blank=True)
    image_pack = models.ForeignKey('ImagePack', models.SET_NULL, related_name='rings', null=True, blank=True)
        
    created_at = models.DateTimeField(auto_now_add=True) # Creation time
    updated_at = models.DateTimeField(auto_now=True) # Last update time
    
    @property
    def final_prices(self):
        extra_money = 0 if self.extra_money is None else self.extra_money
        final_prices_dict = {}
        for i in self.mass:
            price = self.mass[i] * self.material.price
            price += extra_money
            final_prices_dict[i] = price
        return final_prices_dict
    
    def __str__(self):
        return self.title
    
    
class Material(models.Model):
    material = models.CharField(max_length=32)
    price = 17649000 # Will be changed to an API
    
    def __str__(self):
        return self.material

    
class ImagePack(models.Model):
    title = models.CharField(max_length=32, null=True, blank=True)
    images = models.ManyToManyField('Image', related_name='image_pack')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"id: {self.id}  -  {'[No-Title]' if self.title is None else self.title}  -  {len(self.rings.all())} products"
    
    
class Image(models.Model):
    title = models.CharField(max_length=32, null=True, blank=True)
    image = models.ImageField(upload_to='ring/gallery/')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"id: {self.id}  -  {'[No-Title]' if self.title is None else self.title}  -  {len(self.image_pack.all())} image pack(s)"