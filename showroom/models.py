from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Brand(models.Model):
    name = models.CharField(max_length=100, verbose_name="Марка авто")

    def __str__(self):
        return self.name
    
class Car(models.Model):
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE, verbose_name="Марка")
    car_model = models.CharField(max_length=200, verbose_name="Модель")
    year = models.PositiveSmallIntegerField(validators=[MinValueValidator(1885), MaxValueValidator(2026)], verbose_name="Рік випуску")
    price = models.DecimalField(max_digits=10, decimal_places=3, verbose_name="Ціна")

    def __str__(self):
        return f"{self.brand} - {self.car_model}"
    
class CarDetail(models.Model):
    FUEL_CHOICES = [
        ('Бензин', 'Бензин'),
        ('Дизель', 'Дизель'),
        ('Електро', 'Електро'),
        ('Гібрид', 'Гібрид'),
    ]

    DRIVE_CHOICES = [
        ('Передній', 'Передній'),
        ('Задній', 'Задній'),
        ('Повний', 'Повний'),
    ]

    engine_type_volume = models.CharField(max_length=50, null=True, blank=True, verbose_name="Тип та об'єм двигуна")
    fuel_type = models.CharField(max_length=20, choices=FUEL_CHOICES, verbose_name="Тип пального", null=True, blank=True)
    horsepower = models.PositiveIntegerField(null=True, blank=True, verbose_name="Кінські сили")
    drive_type = models.CharField(max_length=20, choices=DRIVE_CHOICES, verbose_name="Привід", null=True, blank=True)
    trim_levels = models.CharField(max_length=200, verbose_name="Комплектація автомобіля")
    mileage = models.FloatField(default=0.0, verbose_name="Пробіг")
    color = models.CharField(max_length=100, verbose_name="Колір")
    condition = models.CharField(max_length=200, verbose_name="Стан")
    car = models.OneToOneField(Car, on_delete=models.CASCADE, related_name='detail', null=True)
    description = models.TextField(verbose_name="Опис")


    def __str__(self):
        return f"{self.car} - Стан: {self.trim_levels} | Пробіг: {self.mileage} км"