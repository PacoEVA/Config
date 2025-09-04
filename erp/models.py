from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.db import models
from datetime import date
from django.core.validators import MinLengthValidator


class UsuarioManager(BaseUserManager):
    def create_user(self, nombre_de_usuario, correo, password, **extra_fields):
        if not correo:
            raise ValueError("El correo electrónico es")
        correo = self.normalize_email(correo)
        extra_fields.setdefault('is_active', True)
        user = self.model(nombre_de_usuario=nombre_de_usuario, correo=correo, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, nombre_de_usuario, correo, password , **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self.create_user(nombre_de_usuario, correo, password, **extra_fields)

class Usuario(AbstractBaseUser, PermissionsMixin):
    
    MUNICIPIOS_CHOICES = [
    ('sd', 'Santo Domingo'),
    ('stgo', 'Santiago'),
    ('la', 'La Vega'),
    ('spm', 'San Pedro de Macorís'),
    ('hn', 'Higüey'),
    ('sc', 'San Cristóbal'),
    ('mj', 'Moca'),
    ('bn', 'Bonao'),
    ('pp', 'Puerto Plata'),
    ('lb', 'La Romana'),
    ('mr', 'Montecristi'),
    ('az', 'Azua'),
    ('bd', 'Barahona'),
    ('sm', 'San Francisco de Macorís'),
    ('nj', 'Nagua'),
    ('cm', 'Cotuí'),
    ('bl', 'Bayaguana'),
    ('bc', 'Boca Chica'),
    ('jf', 'Jarabacoa'),
    ('cn', 'Constanza')
]
    ESTADO_CHOICES = [
        ('a', 'Activo'),
        ('i', 'Inactivo')
    ]
    
    CASA_APTO_CHOICES = [
        ('a', 'Apartamento'),
        ('c', 'Casa')
    ]
    
    nombre = models.CharField(max_length=20)
    apellido = models.CharField(max_length=20)
    nombre_de_usuario = models.CharField(max_length=15, unique=True)
    correo = models.EmailField(unique=True)
    fecha_de_ingreso = models.DateField(default=date.today)
    direccion = models.CharField(max_length=150)
    ciudad = models.CharField(max_length=20, choices=MUNICIPIOS_CHOICES)
    casa_apto = models.CharField(max_length=5, choices=CASA_APTO_CHOICES)
    telefono = models.CharField(max_length=10, unique=True, validators=[MinLengthValidator(10)], null=True, blank=True)
    imagen = models.ImageField(upload_to='fotos_perfil/', null=True, blank=True)
    verificacion = models.CharField(max_length=5, null=False, choices=ESTADO_CHOICES, blank=False, default='a')
    lat = models.FloatField(null=False, blank=False)
    log = models.FloatField(null=False, blank=False)
    
    
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)  

    objects = UsuarioManager()

    USERNAME_FIELD = 'nombre_de_usuario'  
    REQUIRED_FIELDS = ['correo']

    def __str__(self):
        return self.nombre_de_usuario


class Comentarios(models.Model):
    RAZON_CHOICES = [
        ('pedido', 'Pedido'),
        ('mejora', 'Mejora'),
        ('restaurante', 'Restaurante'),
        ('tecnico', 'Tecnico'),
        ('producto', 'Producto')
    ]
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    razon = models.CharField(choices=RAZON_CHOICES, null=False, blank=False)
    tema = models.CharField(max_length=255, null=False, blank=False)
    descripcion = models.TextField(null=False, blank=False)
    fecha = models.DateField(null=False, blank=False, default=date.today)
    respuesta = models.BooleanField(null=False, blank=False, default=False)

    def __str__(self):
        return f"Tema: {self.tema} - Usuario: {self.usuario}"

    class Meta:
        verbose_name = "Comentario"
        verbose_name_plural = "Comentarios"
        ordering = ['fecha']


class Categoria(models.Model):
    ESTADO_CHOICES = [
        ('a', 'Activo'),
        ('i', 'Inactivo')
    ]
    nombre = models.CharField(max_length=255, null=False, blank=False)
    fecha_creada = models.DateField(null=False, blank=False, default=date.today)
    estado = models.CharField(max_length=5, null=False, choices=ESTADO_CHOICES, blank=False, default='a')
    imagen = models.ImageField(upload_to='image_categoria/', null=False, blank=False)

    def __str__(self):
        return f"Categoría: {self.nombre}"

    class Meta:
        verbose_name = "Categoría"
        verbose_name_plural = "Categorías"
        ordering = ['id']

class Restaurante(models.Model):
    ESTADO_CHOICES = [
        ('a', 'Activo'),
        ('i', 'Inactivo')
    ]
    nombre = models.CharField(max_length=255, null=False, blank=False)
    direccion = models.CharField(max_length=255, null=False, blank=False)
    telefono = models.CharField(max_length=15, null=False, blank=False, unique=True)
    correo = models.EmailField(null=True, blank=True, max_length=255, unique=True)
    horario_apertura = models.TimeField(null=False, blank=False)
    horario_cierre = models.TimeField(null=False, blank=False)
    estado = models.CharField(max_length=5, null=False, choices=ESTADO_CHOICES, blank=False, default='a')
    imagen = models.ImageField(upload_to='imagenes_restaurantes/', null=True, blank=True)
    fecha_de_creacion = models.DateField(default=date.today)

    def __str__(self):
        return f"Restaurante: {self.nombre} - Dirección: {self.direccion}"

    class Meta:
        verbose_name = "Restaurante"
        verbose_name_plural = "Restaurantes"
        ordering = ['id']


class Auditoria(models.Model):
    CHOICES = [
        ('CREATE', 'Crear'),
        ('DELETE', 'Eliminar'),
        ('UPDATE', 'Actualizar'),
        ('INSERT', 'Insertar')
    ]

    usuario = models.ForeignKey(Usuario, on_delete=models.SET_NULL, null=True)
    tabla = models.CharField(max_length=50, null=True)
    accion = models.CharField(max_length=50, choices=CHOICES, null=True)
    registro_id = models.IntegerField(null=True)
    fecha_accion = models.DateField(default=date.today)

    def __str__(self):
        return f"Usuario: {self.usuario} - Acción: {self.accion} - Tabla: {self.tabla}"

    class Meta:
        verbose_name = "Auditoría"
        verbose_name_plural = "Auditorías"
        ordering = ['fecha_accion']
        
        
class Producto(models.Model):
    nombre = models.CharField(max_length=30, null=False, blank=False)
    restaurante_id = models.ForeignKey(Restaurante, on_delete=models.CASCADE)
    estado = models.BooleanField(default=True)
    imagen = models.ImageField(upload_to='image_producto/', null=False, blank=False)
    cantidad = models.PositiveIntegerField(null=False, blank=False)
    precio = models.DecimalField(max_digits=10, decimal_places=2, null=False, blank=False)
    fecha_ingreso = models.DateField(null=False, blank=False, default=date.today)
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)
    descripcion = models.TextField(null=False, blank=False)


    def __str__(self):
        return f"Producto: {self.nombre} - Precio: {self.precio}"

    class Meta:
        verbose_name = "Producto"
        verbose_name_plural = "Productos"
        ordering = ['fecha_ingreso']

        
class Pedido(models.Model):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    estado = models.CharField(max_length=20, choices=[('pendiente', 'Pendiente'), ('completado', 'Completado'), ('cancelado', 'Cancelado')])
    producto = models.ManyToManyField(Producto, through='Pedidoproducto')
    Restaurante = models.ManyToManyField(Restaurante)
    direccion = models.CharField(max_length=255, null=False, blank=False)
    total = models.DecimalField(max_digits=10, decimal_places=2, null=False, blank=False)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2, null=False, blank=False)
    itbis = models.DecimalField(max_digits=10, decimal_places=2, null=False, blank=False)
    detalles = models.CharField(max_length=255, null=True, blank=True)
    metodo_pago = models.CharField(max_length=20, choices=[('efectivo', 'Efectivo'), ('tarjeta', 'Tarjeta')])
    procesado = models.BooleanField(default=False)
    fecha_ingreso = models.DateField(null=False, blank=False, default=date.today)

    def __str__(self):
        return f"Pedido: {self.id} - Usuario: {self.usuario}"

    class Meta:
        verbose_name = "Pedido"
        verbose_name_plural = "Pedidos"
        ordering = ['id']
        
class Pedidoproducto(models.Model):
        pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE)
        producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
        cantidad = models.PositiveIntegerField(null=False, blank=False, default=1)
        
        def __str__(self):
            return f"{self.cantidad} x {self.producto} en Pedido #{self.pedido.id}"
        
        
class Pago(models.Model):
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE)
    itbis = models.DecimalField(max_digits=10, decimal_places=2, null=False, blank=False)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2, null=False, blank=False)
    total = models.DecimalField(max_digits=10, decimal_places=2, null=False, blank=False)
    fecha_registro = models.DateField(null=False, blank=False, auto_now_add=True)
    metodo_pago = models.CharField(max_length=20, null=False, blank=False)
    cliente = models.ForeignKey(Usuario, on_delete=models.CASCADE)


    def __str__(self):
        return f"Cliente: {self.cliente} - Restaurante: {self.restaurante} - Pedido ID: {self.pedido.id}"

    class Meta:
        verbose_name = "Pago"
        verbose_name_plural = "Pagos"
        ordering = ['fecha_registro']
    

