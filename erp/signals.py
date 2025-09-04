from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from .models import *
from .auditoria import registrar_auditoria
from .current_user import get_current_user


#productos  
@receiver(post_save, sender=Producto)
def auditoria_producto_save(sender, instance, created, **kwargs):
    usuario = get_current_user()  
    accion = 'CREATE' if created else 'UPDATE'
    id = instance.id
    registrar_auditoria(usuario, sender.__name__, accion, id)

@receiver(post_delete, sender=Producto)
def auditoria_producto_delete(sender, instance, **kwargs):
    usuario = get_current_user()
    id = instance.id
    registrar_auditoria(usuario, sender.__name__, 'DELETE', id)
    
#Usuarios    
    
@receiver(post_save, sender=Usuario)
def auditoria_producto_save(sender, instance, created, **kwargs):
    usuario = get_current_user()  
    accion = 'CREATE' if created else 'UPDATE'
    id = instance.id
    registrar_auditoria(usuario, sender.__name__, accion, id)

@receiver(post_delete, sender=Usuario)
def auditoria_producto_delete(sender, instance, **kwargs):
    usuario = get_current_user()
    id = instance.id
    registrar_auditoria(usuario, sender.__name__, 'DELETE', id)
    
#restaurantes

@receiver(post_save, sender=Restaurante)
def auditoria_producto_save(sender, instance, created, **kwargs):
    usuario = get_current_user() 
    accion = 'CREATE' if created else 'UPDATE'
    id = instance.id
    registrar_auditoria(usuario, sender.__name__, accion, id)

@receiver(post_delete, sender=Restaurante)
def auditoria_producto_delete(sender, instance, **kwargs):
    usuario = get_current_user()
    id = instance.id
    registrar_auditoria(usuario, sender.__name__, 'DELETE', id)
    
#pedido

@receiver(post_save, sender=Pedido)
def auditoria_producto_save(sender, instance, created, **kwargs):
    usuario = get_current_user()  
    accion = 'CREATE' if created else 'UPDATE'
    id = instance.id
    registrar_auditoria(usuario, sender.__name__, accion, id)

@receiver(post_delete, sender=Pedido)
def auditoria_producto_delete(sender, instance, **kwargs):
    usuario = get_current_user()
    id = instance.id
    registrar_auditoria(usuario, sender.__name__, 'DELETE', id)
    
#comentarios

@receiver(post_save, sender=Comentarios)
def auditoria_producto_save(sender, instance, created, **kwargs):
    usuario = get_current_user() 
    accion = 'CREATE' if created else 'UPDATE'
    id = instance.id
    registrar_auditoria(usuario, sender.__name__, accion, id)

@receiver(post_delete, sender=Comentarios)
def auditoria_producto_delete(sender, instance, **kwargs):
    usuario = get_current_user()
    id = instance.id
    registrar_auditoria(usuario, sender.__name__, 'DELETE', id)
    
#categorias

@receiver(post_save, sender=Categoria)
def auditoria_producto_save(sender, instance, created, **kwargs):
    usuario = get_current_user()  
    accion = 'CREATE' if created else 'UPDATE'
    id = instance.id
    registrar_auditoria(usuario, sender.__name__, accion, id)

@receiver(post_delete, sender=Categoria)
def auditoria_producto_delete(sender, instance, **kwargs):
    usuario = get_current_user()
    id = instance.id
    registrar_auditoria(usuario, sender.__name__, 'DELETE', id)    
    
#Pago 

@receiver(post_save, sender=Pago)
def auditoria_producto_save(sender, instance, created, **kwargs):
    usuario = get_current_user()  
    accion = 'CREATE' if created else 'UPDATE'
    id = instance.id
    registrar_auditoria(usuario, sender.__name__, accion, id)

@receiver(post_delete, sender=Pago)
def auditoria_producto_delete(sender, instance, **kwargs):
    usuario = get_current_user()
    id = instance.id
    registrar_auditoria(usuario, sender.__name__, 'DELETE', id)