from django.db import models

# Create your models here.
class Recipie(models.Model):
    recipie_name=models.CharField(max_length=300)
    ingrediants=models.CharField(max_length=300)
    instructions=models.TextField()
    cuisine=models.CharField(max_length=100)
    meal_type = models.CharField(max_length=100)

    image=models.ImageField(upload_to='images',null=True)
    def __str__(self):
        return self.recipie_name


from django.contrib.auth.models import AbstractUser

class MyUser(AbstractUser):
    phone=models.IntegerField(null=True)
    place=models.CharField(max_length=100,null=True)

class Review(models.Model):
    rating=models.IntegerField()
    comment=models.TextField()
    recipe=models.ForeignKey(Recipie,on_delete=models.CASCADE)
    user=models.ForeignKey(MyUser,on_delete=models.CASCADE)
    created=models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.rating