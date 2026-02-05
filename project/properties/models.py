from django.db import models
from accounts.models import CustomUser
from django.core.exceptions import ValidationError

# Create your models here.

class Properties(models.Model):

    class PropertyType(models.TextChoices):

        APARTMENT = 'apartment'
        HOUSE = 'house'
        VILA = 'vila'
        DUPLEX = 'duplex'
        STUDIO = 'studio'
        PENTHOUSE = 'penthouse'
        SHOP = 'shop'
        OFFICE = 'office'
        WAREHOUSE = 'warehouse'
        LANDS = 'lands'

    class Status(models.TextChoices):

        SALE = 'sale'
        RENT = 'rent'

    class Avaliable (models.TextChoices):

        AVALIABLE = 'avaliable'
        SOLD = 'sold'
        RENTED = 'rented'

    title = models.CharField(max_length=50)
    description = models.TextField()
    price = models.DecimalField(max_digits=10,decimal_places=2)
    agent = models.ForeignKey(CustomUser,on_delete=models.CASCADE,limit_choices_to={'role':'agent'},related_name='agents')
    propert_type = models.CharField(max_length=15,choices=PropertyType.choices,null=False)
    status = models.CharField(max_length=15,choices=Status.choices,null=False)
    area = models.IntegerField()
    bedrooms = models.IntegerField()
    bathrooms = models.IntegerField()
    main_image = models.ImageField()
    location = models.CharField(max_length=200)
    avaliable = models.CharField(max_length=15,choices=Avaliable.choices,null=False)
    created_at=models.DateTimeField(auto_now_add=True)









class PropertyImages(models.Model):

    property = models.ForeignKey(Properties,on_delete=models.CASCADE,related_name='images')
    image = models.ImageField(upload_to='properties/')



    # def clean(self):
    #     if self.property and self.property.pk:
    #         existing_image_count = PropertyImages.objects.filter(property=self.property).count()

    #         if not self.pk and existing_image_count >=5:
    #             raise ValidationError('Sorry, you cannot upload more than 5 photos per property.')
        
        
    
    def save(self,*args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)


    def __str__(self):
        return self.property.title