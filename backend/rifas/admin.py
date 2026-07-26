# Register your models here. "controle dos Models"

from django.contrib import admin
from .models import Rifa, Premio, Numero

admin.site.register(Rifa)
admin.site.register(Premio)
admin.site.register(Numero)
