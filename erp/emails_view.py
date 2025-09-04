from django.shortcuts import render, redirect, get_object_or_404
from erp.models import *
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.core.mail import EmailMessage, EmailMultiAlternatives
from django.template.loader import render_to_string
from django.conf import settings

def enviar_correo_confirmacion_pedido(usuario,correo,data):
    try:
        u = usuario
        email = correo
        subject = 'Confirmacion de tu Pedido'
        message = f"Hola, {u}, gracias por confiar en nosotros con tu pedido, te informaremos via correo el estado de tu pedido"
        
        html_content = render_to_string('EMAIL/email_template.html', {'message': message, 'data':data})
        text_content = f"Información del pedido:\n{message}"
        
        email_message = EmailMultiAlternatives(
            subject,
            text_content,
            settings.EMAIL_HOST_USER,
            [email]
        )

        email_message.attach_alternative(html_content, "text/html")
        
        email_message.send()
        return HttpResponse('Se envió el correo')
    
    except Exception as e:
        return HttpResponse(f'Ocurrió un error: {e}')

def enviar_correo_personalizado(request):
    try:
        u = Usuario.objects.get(id=request.POST['id'])
        if request.method == "POST":
            name = u.nombre
            email = u.correo
            subject = request.POST['subject']
            message = request.POST['message']
            
            
            template = render_to_string('EMAIL/email_template.html', {
                'message':message,
                'name': name,
                'email': email
            })
            
            email = EmailMessage(
                subject,
                template,
                settings.EMAIL_HOST_USER,
                [u.correo]
            )
            
            email.fail_silently = False
            email.send()
            return HttpResponse('se envio el correo')

    except Exception as e:
        print(e)
        
def enviar_correo_cancelar(id):
    try:
        u = Usuario.objects.get(id=id)
        name = u.nombre
        email = u.correo
        subject = "Tu pedido se a cancelado"
        message = f"Hola {name}, tu pedido a sido cancelado"
            
            
        template = render_to_string('EMAIL/email_template.html', {
                'message':message,
                'name': name,
                'email': email
            })
            
        email = EmailMessage(
                subject,
                template,
                settings.EMAIL_HOST_USER,
                [u.correo]
            )
            
        email.fail_silently = False
        email.send()
        return HttpResponse('se envio el correo')

    except Exception as e:
        print(e)

def enviar_correo_respuesta_comentario(name, email, subject, message, id):
    try:
        comentarios = Comentarios.objects.get(id=id)
        name = name
        email = email
        subject = subject
        message = message
            
            
        template = render_to_string('EMAIL/email_template.html', {
                'name': name,
                'message':message
            })
            
        email = EmailMessage(
                subject,
                template,
                settings.EMAIL_HOST_USER,
                [email]
            )
            
        email.fail_silently = False
        email.send()
        comentarios.respuesta = True
        comentarios.save()
    except Exception as e:
        print(e)
        
def enviar_correo_delivery(request):
    try:
        u = Usuario.objects.get(id=request.POST['id'])
        pedido = Pedido.objects.get(id=request.POST['id_pedido'])
        name = request.POST['nombre']
        email = request.POST['correo']
        subject = request.POST['titulo']
        message = f"Hola {name}, la ubicación del pedido: {u.direccion}, nombre: {u.nombre}, teléfono: {u.telefono}, información extra: {request.POST['mensaje']}"
        url = f"https://www.google.com/maps?q={u.lat},{u.log}"
        
        html_content = render_to_string('EMAIL/email_delivery.html', {'message': message, 'usuario': u, 'url': url, 'data': pedido})
        text_content = f"Información del pedido:\n{message}"
        
        email_message = EmailMultiAlternatives(
            subject,
            text_content,
            settings.EMAIL_HOST_USER,
            [email]
        )

        email_message.attach_alternative(html_content, "text/html")
        
        email_message.send()
        return HttpResponse('Se envió el correo')
    
    except Exception as e:
        return HttpResponse(f'Ocurrió un error: {e}')