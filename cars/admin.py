
from django.contrib import admin
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin
from .models import Car


# CAR MANAGEMENT
@admin.register(Car)
class CarAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'brand',
        'model',
        'year',
        'price',
        'condition',
        'seller_name',
        'phone',
    )

    list_filter = ('brand', 'year', 'condition')

    search_fields = ('name', 'brand', 'model', 'seller_name')

    list_per_page = 20


# CUSTOMER MANAGEMENT
admin.site.unregister(User)


@admin.register(User)
class CustomUserAdmin(UserAdmin):

    list_display = (
        'username',
        'email',
        'first_name',
        'last_name',
        'is_active',
        'date_joined',
        'last_login',
    )

    list_filter = (
        'is_active',
        'date_joined',
    )

    search_fields = (
        'username',
        'email',
        'first_name',
        'last_name',
    )

    ordering = ('-date_joined',)
