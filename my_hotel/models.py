from django.db import models
from django.contrib.auth.models import AbstractUser
from django.contrib.auth.hashers import check_password

class Document(models.Model):
    """
    Модель для хранения информации о документах гостей
    """
    series = models.CharField(max_length=10)
    number = models.CharField(max_length=20)
    issue_date = models.DateField()
    issued_by = models.CharField(max_length=255)

class Guest(models.Model):
    """
    Модель для хранения информации о гостях отеля
    """
    full_name = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=20)
    birth_date = models.DateField()
    document = models.ForeignKey(Document, on_delete=models.CASCADE, verbose_name="Документ")
    discount = models.DecimalField(max_digits=5, decimal_places=2, default=0)

class User(AbstractUser):
    """
    Модель пользователя с ролями
    """
    ROLE_CHOICES = [
        ('admin', 'Администратор'),
        ('manager', 'Менеджер'),
        ('client', 'Клиент'),
        ('guest', 'Гость'),
    ]

    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='guest')
    guest = models.ForeignKey(Guest, on_delete=models.SET_NULL, null=True, blank=True)


class Category(models.Model):
    """
    Модель для категорий номеров
    """
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()

class Room(models.Model):
    """
    Модель для номеров отеля
    """
    number = models.CharField(max_length=10, unique=True)
    room_count = models.IntegerField()
    bed_count = models.IntegerField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

class Item(models.Model):
    """
    Модель для предметов оснащения номеров
    """
    name = models.CharField(max_length=100)

class Equipment(models.Model):
    """
    Модель для связи категории с предметами оснащения
    """
    сategory = models.ForeignKey(Category, on_delete=models.CASCADE)
    item = models.ForeignKey(Item, on_delete=models.CASCADE)


class Booking(models.Model):
    """
    Модель для бронирования номеров
    """
    guest = models.ForeignKey(Guest, on_delete=models.CASCADE)
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    check_in_date = models.DateField()
    check_out_date = models.DateField()
    total_cost = models.DecimalField(max_digits=10, decimal_places=2)
    is_paid = models.BooleanField(default=False)

class Service(models.Model):
    """
    Модель для дополнительных услуг
    """
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.CharField(max_length=200)

class ServiceProvision(models.Model):
    """
    Модель для учета оказанных услуг
    """
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE)
    service = models.ForeignKey(Service, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)
    service_date = models.DateField()
