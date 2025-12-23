from django.contrib import admin

from django.contrib.admin import ModelAdmin, register, TabularInline, StackedInline

from .models import *

admin.site.site_header = "Galval Motors"
admin.site.site_title = "Galval Motors"
admin.site.index_title = "Bienvenido al Sistema"



class DetalleAdminInline(TabularInline):
    model = Detalle
    extra = 1
    edit_inline = True



@register(Cliente)
class ClienteAdmin(ModelAdmin):
    list_display = ('apellidos', 'nombres', 'genero', 'celular')
    list_display_links = ('nombres', 'apellidos')
    search_fields = ['celular', 'nombres', 'apellidos']
    ordering = ['apellidos', 'nombres']
    fieldsets = [
        ('Datos personales', {'fields': [('nombres', 'apellidos'), ('genero',)]}),
        ('Datos de contacto', {'fields': [('celular'), ]}),
    ]


@register(Moto)
class MotoAdmin(ModelAdmin):
    list_display = ('marca','modelo','color','tipo_motor','estado','precio')
    list_display_links = ('marca','modelo','precio')
    search_fields = ['marca','modelo','color']
    ordering = ['marca','modelo','color']
    fieldsets = [
        ('Datos personales', {'fields': [('marca','modelo','color',)]}),
        ('Datos de contacto', {'fields': [('tipo_motor','estado','precio',) ]}),
    ]



@register(NotaProveedor)
class NotaProveedorAdmin(ModelAdmin):
    inlines = (DetalleAdminInline,)


@register(Proveedor)
class ProveedorAdmin(ModelAdmin):
    list_display = ('nombre', 'direccion', 'celular', 'email')
    list_display_links = ('nombre', 'direccion', 'celular')
    search_fields = ['nombre', 'direccion', 'celular']
    ordering = ['nombre', 'direccion', 'celular']
    fieldsets = [
        ('Datos personales', {'fields': [('nombre','direccion',)]}),
        ('Datos de contacto', {'fields': [('celular','email')]}),
    ]



@register(Recibo)
class ReciboAdmin(ModelAdmin):
    list_display = ('fecha', 'monto_total', 'venta')
    list_display_links = ('fecha', 'monto_total', 'venta')
    search_fields = ['fecha', 'venta']
    ordering = ['fecha', 'monto_total', 'venta']
    fieldsets = [
        ('Datos personales', {'fields': [('monto_total', 'venta',)]}),
        ('Datos de contacto', {'fields': [('fecha'), ]}),
    ]



@register(Vendedor)
class VendedorAdmin(ModelAdmin):
    list_display = ('nombres','apellidos','genero', 'celular')
    list_display_links = ('nombres', 'apellidos')
    search_fields = ['celular', 'nombres', 'apellidos']
    ordering = ['apellidos', 'nombres']
    fieldsets = [
        ('Datos personales', {'fields': [('nombres','apellidos','genero', )]}),
        ('Datos de contacto', {'fields': [('celular'), ]}),
    ]



@register(Venta)
class VentaAdmin(ModelAdmin):
    list_display = ('tipo_pago','chasis','fecha_venta','precio','moto','vendedor','cliente')
    list_display_links = ('vendedor','cliente')
    search_fields = ['vendedor','cliente']
    ordering = ['vendedor','cliente']
    fieldsets = [
        ('Datos personales', {'fields': [('precio','moto','vendedor','cliente',)]}),
        ('Datos de contacto', {'fields': [('tipo_pago','chasis','fecha_venta'), ]}),
    ]


@register(Inventario)
class InventarioAdmin(ModelAdmin):
    list_display = ('cantidad','fecha_registro','moto',)
    list_display_links = ('fecha_registro',)
    search_fields = ['fecha_registro']
    ordering = ['fecha_registro','cantidad']
    fieldsets = [
        ('Datos personales', {'fields': [('fecha_registro','moto',)]}),
        ('Datos de contacto', {'fields': [('cantidad'), ]}),
    ]

