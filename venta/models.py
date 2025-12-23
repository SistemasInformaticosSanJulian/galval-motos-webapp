from django.db import models


class Cliente(models.Model):
    GENEROS = [
        ('M', 'Masculino'),
        ('F', 'Femenino')
    ]

    nombres = models.CharField(max_length=35, )
    apellidos = models.CharField(max_length=50)
    genero = models.CharField(max_length=1, choices=GENEROS, default='M')
    celular = models.CharField(max_length=10, verbose_name='Celular')

    def __str__(self):
        return "%s %s" % (self.nombres, self.apellidos)

    class Meta:
        managed = False
        db_table = 'cliente'


class Detalle(models.Model):
    cantidad = models.IntegerField()
    precio_unitario = models.IntegerField()
    precio_total = models.IntegerField()
    moto = models.ForeignKey('Moto', models.DO_NOTHING)
    nota_proveedor = models.ForeignKey('NotaProveedor', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'detalle'


class Inventario(models.Model):
    cantidad = models.IntegerField()
    fecha_registro = models.DateField()
    moto = models.ForeignKey('Moto', models.DO_NOTHING)

    def __str__(self):
        return "%s %s %s" % (self.cantidad, self.fecha_registro, self.moto)

    class Meta:
        managed = False
        db_table = 'inventario'


class Moto(models.Model):
    MARCAS = [
        ('Honda', 'Honda'),
        ('Boxer', 'Boxer'),
    ]

    COLORES = [
        ('Rojo', 'Rojo'),
        ('Negro', 'Negro'),
    ]

    ESTADOS = [
        ('N', 'Nuevo'),
        ('SN', 'Semi Nuevo'),
    ]

    marca = models.CharField(max_length=30, choices=MARCAS)
    modelo = models.CharField(max_length=30)
    color = models.CharField(max_length=20, choices=COLORES)
    tipo_motor = models.CharField(max_length=50)
    estado = models.CharField(max_length=7, choices=ESTADOS, default='N')
    precio = models.IntegerField(verbose_name='Precio .Bs')

    def __str__(self):
        return "%s %s %s" % (self.marca, self.modelo, self.color)

    class Meta:
        managed = False
        db_table = 'moto'


class NotaProveedor(models.Model):
    fecha_pedido = models.DateField()
    fecha_entrega = models.DateField(blank=True, null=True)
    estado = models.CharField(max_length=1)
    proveedor = models.ForeignKey('Proveedor', models.DO_NOTHING)

    def __str__(self):
        return "%s %s %s" % (self.fecha_pedido, self.fecha_entrega, self.estado)

    class Meta:
        managed = False
        db_table = 'nota_proveedor'


class Proveedor(models.Model):
    nombre = models.CharField(max_length=50)
    direccion = models.CharField(max_length=150)
    celular = models.CharField(max_length=10)
    email = models.CharField(max_length=30)

    def __str__(self):
        return "%s %s %s" % (self.nombre, self.direccion, self.celular)

    class Meta:
        managed = False
        db_table = 'proveedor'


class Recibo(models.Model):
    fecha = models.DateField()
    monto_total = models.IntegerField()
    venta = models.ForeignKey('Venta', models.DO_NOTHING)

    def __str__(self):
        return "%s %s %s" % (self.fecha, self.monto_total, self.venta)

    class Meta:
        managed = False
        db_table = 'recibo'


class Vendedor(models.Model):
    GENEROS = [
        ('M', 'Masculino'),
        ('F', 'Femenino')
    ]

    nombres = models.CharField(max_length=35)
    apellidos = models.CharField(max_length=50)
    genero = models.CharField(max_length=1, choices=GENEROS, default='M', )
    celular = models.CharField(max_length=10)

    def __str__(self):
        return "%s %s" % (self.nombres, self.apellidos,)

    class Meta:
        managed = False
        db_table = 'vendedor'


class Venta(models.Model):
    TIPOS_PAGO = [
        ('E', 'Efectivo'),
        ('Q', 'QR')
    ]

    tipo_pago = models.CharField(max_length=1, choices=TIPOS_PAGO, default='E')
    chasis = models.CharField(max_length=30)
    fecha_venta = models.DateField()
    precio = models.IntegerField(verbose_name='Precio .Bs')
    moto = models.ForeignKey(Moto, models.DO_NOTHING)
    vendedor = models.ForeignKey(Vendedor, models.DO_NOTHING)
    cliente = models.ForeignKey(Cliente, models.DO_NOTHING)

    def __str__(self):
        return "%s %s" % (self.vendedor, self.cliente)

    class Meta:
        managed = False
        db_table = 'venta'
