from django.contrib import admin
from .models import CarMake, CarModel
class CarModelInline(admin.TabularInline):
    model = CarModel
@admin.register(CarMake)
class CarMakeAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    inlines = [CarModelInline]
@admin.register(CarModel)
class CarModelAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "make", "year")
