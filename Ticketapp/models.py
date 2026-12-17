from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Movie(models.Model):
    title = models.CharField(max_length=200)

    description = models.TextField()

    genre = models.CharField(max_length=100)

    language = models.CharField(max_length=50)

    duration = models.IntegerField()

    release_date = models.DateField()

    poster = models.ImageField(upload_to='movie_posters/')

    def __str__(self):
        return self.title

class Theatre(models.Model):
    name = models.CharField(max_length=100)

    location = models.CharField(max_length=200)
    
    address = models.TextField()

    def __str__(self):
        return self.name

class Show(models.Model):
    movie = models.ForeignKey(
        Movie,
        on_delete=models.CASCADE
    )
    theatre = models.ForeignKey(
        Theatre,
        on_delete=models.CASCADE
    )
    show_date = models.DateField()

    show_time = models.TimeField()

    ticket_price = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )
    total_seats = models.IntegerField(default=100)
    
    def __str__(self):
        return f"{self.movie.title}-{self.theatre.name}"
    

class Booking(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)

    show = models.ForeignKey(Show,on_delete=models.CASCADE)

    selected_seats = models.CharField(max_length=100)

    total_price =models.DecimalField(max_digits=10,decimal_places=2)

    booking_date = models.DateTimeField(auto_now_add=True)

    payment_status = models.CharField(max_length=20,default='PENDING')

    def __str__(self):
        return f"{self.user.username}-{self.show.movie.title}"

