from django.contrib import admin
from .models import Car, Company, CarCompany, Rental
# Register your models here.


class CarAdmin(admin.ModelAdmin):
    list_display = ('brand','model','year','price_per_day')
    search_fields = ('brand','model')
 
class CompanyAdmin(admin.ModelAdmin):
    list_display = ('name','address')
    search_fields = ('name','address')

class CarCompanyAdmin(admin.ModelAdmin):
    list_display = ('car','company')
    search_fields = ('car','company')


class RentalAdmin(admin.ModelAdmin):
    list_display = ('car','user','start_date','end_date','total_price')
    search_fields = ('car','user')

admin.site.register(Car, CarAdmin)
admin.site.register(Company, CompanyAdmin)
admin.site.register(CarCompany, CarCompanyAdmin)
admin.site.register(Rental, RentalAdmin)

