from django.db import models
from django.contrib.auth.models import User
class Room(models.Model):
    number = models.IntegerField()
    price = models.FloatField()
    copacity = models.IntegerField()
    category_choices = [
        ('econom', 'Econom'), ('standart', 'Standart'), ('luxury', 'Luxury')
    ]
    category = models.CharField(max_length=20, choices=category_choices)
    image = models.ImageField(upload_to='Room_pictures')
    def __str__(self):
        return f'Room number {self.number}'

class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="Bookings")
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name="Bookings")
    start_date = models.DateField()
    end_date = models.DateField()
    creation_time = models.DateTimeField(auto_now_add=True)