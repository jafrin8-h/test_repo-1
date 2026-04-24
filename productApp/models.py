from django.db import models

# Create your models here.


class brand_table(models.Model):
    title = models.CharField (max_length= 199)
    description = models.TextField()


    def __str__(self):
        return self.title
    
class category_table(models.Model):
    title = models.CharField(max_length=199)
    description = models.TextField(blank=True , null=True)


    def __str__(self):
        return self.title    
    

class test_table(models.Model):
    name=models.CharField(max_length=199)
    description=models.TextField()
    price=models.IntegerField()
    weight=models.FloatField()
    active=models.BooleanField() 
    email=models.EmailField()
    Entry_Date=models.DateField()


    choose_brand=models.ForeignKey(brand_table,on_delete=models.CASCADE , related_name="choose_brand" )
    choose_multiple_brand=models.ManyToManyField(brand_table,related_name="brand_table_info")
    choose_unique_brand=models.OneToOneField(brand_table,on_delete=models.CASCADE,related_name="choose_unique_brand")


class product_table(models.Model):
    name=models.CharField(max_length=199)
    slug=models.SlugField(max_length=199,unique=True)
    description=models.TextField(null=True,blank=True)
    price=models.DecimalField(max_digits=10,decimal_places=2)
    old_price=models.DecimalField(max_digits=10,decimal_places=2)
    stock=models.PositiveIntegerField(default=0)
    is_active=models.BooleanField(default=0)
    choose_brand=models.ForeignKey(brand_table,on_delete=models.CASCADE)
    choose_category=models.ForeignKey(category_table,on_delete=models.CASCADE)
    image=models.ImageField(upload_to='product_img/',blank=True,null=True)


    def __str__(self):
        return self.name 


    
