from datetime import date
from .models import Auditoria

def registrar_auditoria(usuario, tabla, accion, id):
    
    if not usuario or not getattr(usuario, 'is_authenticated', False):
        usuario = None
    
    Auditoria.objects.create(
        usuario=usuario,
        tabla=tabla,
        accion=accion,
        fecha_accion=date.today(),
        registro_id=id
    )
    