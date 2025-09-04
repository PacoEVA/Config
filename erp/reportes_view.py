from django.shortcuts import render, redirect, get_object_or_404
from erp.models import *
from django.contrib.auth import login,logout
from .forms import *
from django.contrib import messages
from io import BytesIO
from django.http import HttpResponse
from django.template.loader import get_template
from xhtml2pdf import pisa
import pandas as pd
from datetime import datetime

def index_reportes(request):
    if request.method == 'POST':
        tabla = request.POST.get('tabla')
        if tabla == 'erp_pedido':
            return redirect('reporte_pago')
        elif tabla == 'erp_producto':
            return redirect('reporte_productos')
        elif tabla == 'erp_restaurante':
            return redirect('reporte_restaurantes')
        elif tabla == 'erp_usuario':
            return redirect('reporte_usuarios')
        elif tabla == 'erp_auditoria':
            return redirect('reporte_auditorias')
        elif tabla == 'erp_comentarios':
            return redirect('reporte_comentarios')
        elif tabla == 'erp_categoria':
            return redirect('reporte_categoria')
        elif tabla == 'erp_pago':
            return redirect('reporte_pagos')
        pass
    return render(request, 'REPORTES/index.html')


#Pedidos
def reporte_pedidos_completados(request):
    pedidos = Pedido.objects.filter(estado='completado').select_related('usuario').prefetch_related('Restaurante')

    fecha_inicio = request.GET.get('fecha_inicio')
    fecha_fin = request.GET.get('fecha_fin')

    if fecha_inicio and fecha_fin:
        try:
            fecha_i = datetime.strptime(fecha_inicio, "%Y-%m-%d")
            fecha_f = datetime.strptime(fecha_fin, "%Y-%m-%d")
            pedidos = pedidos.filter(fecha_ingreso__range=(fecha_i, fecha_f))
        except ValueError:
            pass  

    return render(request, 'REPORTES/pedidos_completados.html', {
        'pedidos': pedidos
    })
    
def generar_pdf_pedidos(request):
    pedidos = Pedido.objects.filter(estado='completado').select_related('usuario').prefetch_related('Restaurante')
    
    fecha_inicio = request.GET.get('fecha_inicio')
    fecha_fin = request.GET.get('fecha_fin')

    if fecha_inicio and fecha_fin:
        try:
            fecha_i = datetime.strptime(fecha_inicio, "%Y-%m-%d")
            fecha_f = datetime.strptime(fecha_fin, "%Y-%m-%d")
            pedidos = pedidos.filter(fecha_ingreso__range=(fecha_i, fecha_f))
        except ValueError:
            pass

    template_path = 'REPORTES/reporte_de_pagos_pdf.html'
    context = {'pedidos': pedidos}
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="pedidos_completados.pdf"'
    
    template = get_template(template_path)
    html = template.render(context)

    pisa_status = pisa.CreatePDF(html, dest=response)
    if pisa_status.err:
        return HttpResponse('Hubo un error al generar el PDF', status=500)
    return response

def generar_excel_pedidos(request):
    pedidos = Pedido.objects.filter(estado='completado').select_related('usuario').prefetch_related('Restaurante')
    
    fecha_inicio = request.GET.get('fecha_inicio')
    fecha_fin = request.GET.get('fecha_fin')

    if fecha_inicio and fecha_fin:
        try:
            fecha_i = datetime.strptime(fecha_inicio, "%Y-%m-%d")
            fecha_f = datetime.strptime(fecha_fin, "%Y-%m-%d")
            pedidos = pedidos.filter(fecha_ingreso__range=(fecha_i, fecha_f))
        except ValueError:
            pass

    
    data = []
    for pedido in pedidos:
        restaurantes = ", ".join([r.nombre for r in pedido.Restaurante.all()])
        data.append({
            'Cliente': pedido.usuario.nombre,
            'Restaurante(s)': restaurantes,
            'Fecha': pedido.fecha_ingreso.strftime("%d/%m/%Y"),
            'Total (€)': pedido.total,
        })

   
    df = pd.DataFrame(data)

    
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename="pedidos_completados.xlsx"'

    
    with pd.ExcelWriter(response, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Pedidos')

    return response

#Productos
def reporte_productos(request):
    productos = Producto.objects.select_related('categoria', 'restaurante_id')
    categorias = Categoria.objects.filter(estado='a')

    categoria_id = request.GET.get('categoria')

    if categoria_id:
        productos = productos.filter(categoria_id=categoria_id)
        
    return render(request, 'REPORTES/reporte_productos.html', {
        'productos': productos,
        'categorias': categorias,
    })
    
def generar_pdf_productos(request):
    productos = Producto.objects.select_related('categoria', 'restaurante_id')

    categoria_id = request.GET.get('categoria')

    if categoria_id:
        productos = productos.filter(categoria_id=categoria_id)

    template_path = 'REPORTES/reporte_productos_pdf.html'
    context = {'productos': productos}
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="productos.pdf"'
    
    template = get_template(template_path)
    html = template.render(context)

    pisa_status = pisa.CreatePDF(html, dest=response)
    if pisa_status.err:
        return HttpResponse('Hubo un error al generar el PDF', status=500)
    return response

def generar_excel_productos(request):
    productos = Producto.objects.select_related('categoria', 'restaurante_id')

    categoria_id = request.GET.get('categoria')

    if categoria_id:
        productos = productos.filter(categoria_id=categoria_id)

    data = []
    for producto in productos:
        data.append({
            'Nombre': producto.nombre,
            'Estado': producto.estado,
            'Categoria': producto.categoria.nombre,
            'Cantidad': producto.cantidad,
            'Precio': producto.precio,
        })


    df = pd.DataFrame(data)


    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename="reporte_productos.xlsx"'


    with pd.ExcelWriter(response, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Pedidos')

    return response

#Usuarios
def reporte_usuarios(request):
    usuarios = Usuario.objects.all()

    fecha_inicio = request.GET.get('fecha_inicio')
    fecha_fin = request.GET.get('fecha_fin')
    if fecha_inicio and fecha_fin:
        try:
            fecha_i = datetime.strptime(fecha_inicio, "%Y-%m-%d")
            fecha_f = datetime.strptime(fecha_fin, "%Y-%m-%d")
            usuarios = usuarios.filter(fecha_de_ingreso__range=(fecha_i, fecha_f))
        except ValueError:
            pass  

    
    estado = request.GET.get('verificacion')
    if estado in ['a', 'i']:
        usuarios = usuarios.filter(verificacion=estado)

    
    ciudad = request.GET.get('ciudad')
    if ciudad:
        usuarios = usuarios.filter(ciudad=ciudad)
        
    return render(request, 'REPORTES/reporte_usuarios.html', {
        'usuarios': usuarios,
    })
    
def generar_pdf_usuarios(request):
    usuarios = Usuario.objects.all()

    fecha_inicio = request.GET.get('fecha_inicio')
    fecha_fin = request.GET.get('fecha_fin')
    if fecha_inicio and fecha_fin:
        try:
            fecha_i = datetime.strptime(fecha_inicio, "%Y-%m-%d")
            fecha_f = datetime.strptime(fecha_fin, "%Y-%m-%d")
            usuarios = usuarios.filter(fecha_de_ingreso__range=(fecha_i, fecha_f))
        except ValueError:
            pass  

    
    estado = request.GET.get('verificacion')
    if estado in ['a', 'i']:
        usuarios = usuarios.filter(verificacion=estado)

    
    ciudad = request.GET.get('ciudad')
    if ciudad:
        usuarios = usuarios.filter(ciudad=ciudad)

    template_path = 'REPORTES/reporte_usuarios_pdf.html'  
    context = {'usuarios': usuarios}
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="Usuarios.pdf"'
    
    template = get_template(template_path)
    html = template.render(context)

    pisa_status = pisa.CreatePDF(html, dest=response)
    if pisa_status.err:
        return HttpResponse('Hubo un error al generar el PDF', status=500)
    return response

def generar_excel_usuarios(request):
    usuarios = Usuario.objects.all()

    fecha_inicio = request.GET.get('fecha_inicio')
    fecha_fin = request.GET.get('fecha_fin')
    if fecha_inicio and fecha_fin:
        try:
            fecha_i = datetime.strptime(fecha_inicio, "%Y-%m-%d")
            fecha_f = datetime.strptime(fecha_fin, "%Y-%m-%d")
            usuarios = usuarios.filter(fecha_de_ingreso__range=(fecha_i, fecha_f))
        except ValueError:
            pass   

  
    estado = request.GET.get('verificacion')
    if estado in ['a', 'i']:
        usuarios = usuarios.filter(verificacion=estado)

 
    ciudad = request.GET.get('ciudad')
    if ciudad:
        usuarios = usuarios.filter(ciudad=ciudad)

 
    data = []
    for usuario in usuarios:
        data.append({
            'Usuario': usuario.nombre_de_usuario,
            'Correo': usuario.correo,
            'Fecha de Ingreso': usuario.fecha_de_ingreso,
            'Telefono': usuario.telefono,
        })

 
    df = pd.DataFrame(data)
 
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename="reporte_productos.xlsx"'

 
    with pd.ExcelWriter(response, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Pedidos')

    return response

#Pagos
def reporte_pagos(request):
    pagos = Pago.objects.all()

    fecha_inicio = request.GET.get('fecha_inicio')
    fecha_fin = request.GET.get('fecha_fin')
    if fecha_inicio and fecha_fin:
        try:
            fecha_i = datetime.strptime(fecha_inicio, "%Y-%m-%d")
            fecha_f = datetime.strptime(fecha_fin, "%Y-%m-%d")
            pagos = Pago.objects.filter(fecha_registro__range=(fecha_i, fecha_f))
        except ValueError:
            pass 

 
    metodo = request.GET.get('metodo_pago')
    if metodo in ['tarjeta', 'efectivo']:
        pagos = Pago.objects.filter(metodo_pago=metodo)
        
    return render(request, 'REPORTES/reporte_pagos.html', {
        'pagos': pagos,
    })
    
def generar_pdf_pagos(request):
    pagos = Pago.objects.all()

    fecha_inicio = request.GET.get('fecha_inicio')
    fecha_fin = request.GET.get('fecha_fin')
    if fecha_inicio and fecha_fin:
        try:
            fecha_i = datetime.strptime(fecha_inicio, "%Y-%m-%d")
            fecha_f = datetime.strptime(fecha_fin, "%Y-%m-%d")
            pagos = Pago.objects.filter(fecha_registro__range=(fecha_i, fecha_f))
        except ValueError:
            pass 

 
    metodo = request.GET.get('metodo_pago')
    if metodo in ['tarjeta', 'efectivo']:
        pagos = Pago.objects.filter(metodo_pago=metodo)

    template_path = 'REPORTES/reporte_pagos_pdf.html'   
    context = {'pagos': pagos}
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="Pagos.pdf"'
    
    template = get_template(template_path)
    html = template.render(context)

    pisa_status = pisa.CreatePDF(html, dest=response)
    if pisa_status.err:
        return HttpResponse('Hubo un error al generar el PDF', status=500)
    return response

def generar_excel_pagos(request):
    pagos = Pago.objects.all()

    fecha_inicio = request.GET.get('fecha_inicio')
    fecha_fin = request.GET.get('fecha_fin')
    if fecha_inicio and fecha_fin:
        try:
            fecha_i = datetime.strptime(fecha_inicio, "%Y-%m-%d")
            fecha_f = datetime.strptime(fecha_fin, "%Y-%m-%d")
            pagos = pagos.filter(fecha_registro__range=(fecha_i, fecha_f))
        except ValueError:
            pass 

 
    metodo = request.GET.get('metodo_pago')
    if metodo in ['tarjeta', 'efectivo']:
        pagos = pagos.filter(metodo_pago=metodo)

 
    data = []
    for pago in pagos:
        data.append({
            'Pedido_id': pago.pedido,
            'Cliente': pago.cliente,
            'Fecha de registro': pago.fecha_registro,
            'metodo de pago': pago.metodo_pago,
            'Total': pago.total,
        })

 
    df = pd.DataFrame(data)

 
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename="reporte_productos.xlsx"'

 
    with pd.ExcelWriter(response, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Pedidos')

    return response

#Categorias
def reporte_categorias(request):
    categorias = Categoria.objects.all()

    fecha_inicio = request.GET.get('fecha_inicio')
    fecha_fin = request.GET.get('fecha_fin')
    if fecha_inicio and fecha_fin:
        try:
            fecha_i = datetime.strptime(fecha_inicio, "%Y-%m-%d")
            fecha_f = datetime.strptime(fecha_fin, "%Y-%m-%d")
            categorias = Categoria.objects.filter(fecha_creada__range=(fecha_i, fecha_f))
        except ValueError:
            pass 

 
    estado = request.GET.get('estado')
    if estado in ['a', 'i']:
        categorias = Categoria.objects.filter(estado=estado)
        
    return render(request, 'REPORTES/reporte_categorias.html', {
        'categorias': categorias,
    })

def generar_pdf_categorias(request):
    categorias = Categoria.objects.all()

    fecha_inicio = request.GET.get('fecha_inicio')
    fecha_fin = request.GET.get('fecha_fin')
    if fecha_inicio and fecha_fin:
        try:
            fecha_i = datetime.strptime(fecha_inicio, "%Y-%m-%d")
            fecha_f = datetime.strptime(fecha_fin, "%Y-%m-%d")
            categorias = Categoria.objects.filter(fecha_creada__range=(fecha_i, fecha_f))
        except ValueError:
            pass 

 
    estado = request.GET.get('estado')
    if estado in ['a', 'i']:
        categorias = Categoria.objects.filter(estado=estado)

    template_path = 'REPORTES/reporte_categorias_pdf.html' 
    context = {'categorias': categorias}
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="Categorias.pdf"'
    
    template = get_template(template_path)
    html = template.render(context)

    pisa_status = pisa.CreatePDF(html, dest=response)
    if pisa_status.err:
        return HttpResponse('Hubo un error al generar el PDF', status=500)
    return response

def generar_excel_categorias(request):
    categorias = Categoria.objects.all()

    fecha_inicio = request.GET.get('fecha_inicio')
    fecha_fin = request.GET.get('fecha_fin')
    if fecha_inicio and fecha_fin:
        try:
            fecha_i = datetime.strptime(fecha_inicio, "%Y-%m-%d")
            fecha_f = datetime.strptime(fecha_fin, "%Y-%m-%d")
            categorias = Categoria.filter(fecha_creada__range=(fecha_i, fecha_f))
        except ValueError:
            pass 
 
    estado = request.GET.get('estado')
    if estado in ['a', 'i']:
        categorias = Categoria.filter(estado=estado)

 
    data = []
    for categoria in categorias:
        data.append({
            'Categoria_ID': categoria.pk,
            'Nombre': categoria.nombre,
            'Fecha de Creacion': categoria.fecha_creada,
            'Estado': categoria.estado,
        })

 
    df = pd.DataFrame(data)

 
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename="reporte_productos.xlsx"'

 
    with pd.ExcelWriter(response, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Pedidos')

    return response

#Restaurantes
def reporte_restaurantes(request):
    restaurantes = Restaurante.objects.all()

    fecha_inicio = request.GET.get('fecha_inicio')
    fecha_fin = request.GET.get('fecha_fin')
    if fecha_inicio and fecha_fin:
        try:
            fecha_i = datetime.strptime(fecha_inicio, "%Y-%m-%d")
            fecha_f = datetime.strptime(fecha_fin, "%Y-%m-%d")
            restaurantes = Restaurante.objects.filter(fecha_de_creacion__range=(fecha_i, fecha_f))
        except ValueError:
            pass
    
    hora_apertura = request.GET.get('hora_apertura')
    hora_cierre = request.GET.get('hora_cierre')
    
    if hora_apertura:
        restaurantes = Restaurante.objects.filter(horario_apertura=hora_apertura)
        
    if hora_cierre:
        restaurantes = Restaurante.objects.filter(horario_cierre=hora_cierre)
        
    if hora_apertura and hora_cierre:
        restaurantes = Restaurante.objects.filter(horario_apertura=hora_apertura, horario_cierre=hora_cierre)
        
         

 
    estado = request.GET.get('estado')
    if estado in ['a', 'i']:
        restaurantes = Restaurante.objects.filter(estado=estado)
        
    return render(request, 'REPORTES/reporte_restaurantes.html', {
        'restaurantes': restaurantes,
    })
    
def generar_pdf_restaurantes(request):
    restaurantes = Restaurante.objects.all()

    fecha_inicio = request.GET.get('fecha_inicio')
    fecha_fin = request.GET.get('fecha_fin')
    if fecha_inicio and fecha_fin:
        try:
            fecha_i = datetime.strptime(fecha_inicio, "%Y-%m-%d")
            fecha_f = datetime.strptime(fecha_fin, "%Y-%m-%d")
            restaurantes = Restaurante.filter(fecha_de_creacion__range=(fecha_i, fecha_f))
        except ValueError:
            pass
    
    hora_apertura = request.GET.get('hora_apertura')
    hora_cierre = request.GET.get('hora_cierre')
    
    if hora_apertura:
        restaurantes = Restaurante.filter(hora_apertura=hora_apertura)
        
    if hora_cierre:
        restaurantes = Restaurante.filter(hora_cierre=hora_cierre)
        
    if hora_apertura and hora_cierre:
        restaurantes = Restaurante.filter(hora_apertura=hora_apertura, hora_cierre=hora_cierre)
        
         

 
    estado = request.GET.get('estado')
    if estado in ['a', 'i']:
        restaurantes = Restaurante.filter(estado=estado)

    template_path = 'REPORTES/reporte_restaurantes_pdf.html'   
    context = {'restaurantes': restaurantes}
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="Restaurantes.pdf"'
    
    template = get_template(template_path)
    html = template.render(context)

    pisa_status = pisa.CreatePDF(html, dest=response)
    if pisa_status.err:
        return HttpResponse('Hubo un error al generar el PDF', status=500)
    return response    
    
def generar_excel_restaurantes(request):
    restaurantes = Restaurante.objects.all()

    fecha_inicio = request.GET.get('fecha_inicio')
    fecha_fin = request.GET.get('fecha_fin')
    if fecha_inicio and fecha_fin:
        try:
            fecha_i = datetime.strptime(fecha_inicio, "%Y-%m-%d")
            fecha_f = datetime.strptime(fecha_fin, "%Y-%m-%d")
            restaurantes = Restaurante.filter(fecha_creada__range=(fecha_i, fecha_f))
        except ValueError:
            pass
    
    hora_apertura = request.GET.get('hora_apertura')
    hora_cierre = request.GET.get('hora_cierre')
    
    if hora_apertura:
        restaurantes = Restaurante.filter(hora_apertura=hora_apertura)
        
    if hora_cierre:
        restaurantes = Restaurante.filter(hora_cierre=hora_cierre)
        
    if hora_apertura and hora_cierre:
        restaurantes = Restaurante.filter(hora_apertura=hora_apertura, hora_cierre=hora_cierre)
        
         
 
    estado = request.GET.get('estado')
    if estado in ['a', 'i']:
        restaurantes = Restaurante.filter(estado=estado)
 
    data = []
    for restaurante in restaurantes:
        data.append({
            'Nombre': restaurante.nombre,
            'Fecha de creacion': restaurante.fecha_de_creacion,
            'Estado': restaurante.estado,
            'Correo': restaurante.correo,
            'Horario': f"{restaurante.horario_apertura} / {restaurante.horario_cierre}",
        })

 
    df = pd.DataFrame(data)

 
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename="reporte_productos.xlsx"'
 
    with pd.ExcelWriter(response, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Pedidos')

    return response

#Auditorias
def reporte_auditorias(request):
    auditoria = Auditoria.objects.all()

    fecha_inicio = request.GET.get('fecha_inicio')
    fecha_fin = request.GET.get('fecha_fin')
    if fecha_inicio and fecha_fin:
        try:
            fecha_i = datetime.strptime(fecha_inicio, "%Y-%m-%d")
            fecha_f = datetime.strptime(fecha_fin, "%Y-%m-%d")
            auditoria = Auditoria.objects.filter(fecha_accion__range=(fecha_i, fecha_f))
        except ValueError:
            pass         

 
    tabla = request.GET.get('tabla')
    if tabla in ['Producto', 'Usuario', 'Restaurante', 'Categoria', 'Pedido', 'Commentario']:
        auditoria = Auditoria.objects.filter(tabla=tabla)
        
    accion = request.GET.get('accion')
    if accion in ['CREATE', 'UPDATE', 'DELETE', 'INSERT']:
        auditoria = Auditoria.objects.filter(accion=accion)
        
    return render(request, 'REPORTES/reporte_auditorias.html', {
        'auditorias': auditoria,
    })
    
def generar_pdf_auditorias(request):
    auditoria = Auditoria.objects.all()

    fecha_inicio = request.GET.get('fecha_inicio')
    fecha_fin = request.GET.get('fecha_fin')
    if fecha_inicio and fecha_fin:
        try:
            fecha_i = datetime.strptime(fecha_inicio, "%Y-%m-%d")
            fecha_f = datetime.strptime(fecha_fin, "%Y-%m-%d")
            auditoria = Auditoria.objects.filter(fecha_accion__range=(fecha_i, fecha_f))
        except ValueError:
            pass         

 
    tabla = request.GET.get('tabla')
    if tabla in ['Producto', 'Usuario', 'Restaurante', 'Categoria', 'Pedido', 'Commentario']:
        auditoria = Auditoria.objects.filter(tabla=tabla)
        
    accion = request.GET.get('accion')
    if accion in ['CREATE', 'UPDATE', 'DELETE', 'INSERT']:
        auditoria = Auditoria.objects.filter(accion=accion)

    template_path = 'REPORTES/reporte_auditorias_pdf.html'   
    context = {'auditorias': auditoria}
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="Auditorias.pdf"'
    
    template = get_template(template_path)
    html = template.render(context)

    pisa_status = pisa.CreatePDF(html, dest=response)
    if pisa_status.err:
        return HttpResponse('Hubo un error al generar el PDF', status=500)
    return response

def generar_excel_auditorias(request):
    auditoria = Auditoria.objects.all()

    fecha_inicio = request.GET.get('fecha_inicio')
    fecha_fin = request.GET.get('fecha_fin')
    if fecha_inicio and fecha_fin:
        try:
            fecha_i = datetime.strptime(fecha_inicio, "%Y-%m-%d")
            fecha_f = datetime.strptime(fecha_fin, "%Y-%m-%d")
            auditoria = Auditoria.objects.filter(fecha_accion__range=(fecha_i, fecha_f))
        except ValueError:
            pass         

    tabla = request.GET.get('tabla')
    if tabla in ['Producto', 'Usuario', 'Restaurante', 'Categoria', 'Pedido', 'Commentario']:
        auditoria = Auditoria.objects.filter(tabla=tabla)
        
    accion = request.GET.get('accion')
    if accion in ['CREATE', 'UPDATE', 'DELETE', 'INSERT']:
        auditoria = Auditoria.objects.filter(accion=accion)
        
    data = []
    for auditoria in auditoria:
        data.append({
            'Usuario': auditoria.usuario,
            'Tabla': auditoria.tabla,
            'Accion': auditoria.accion,
            'Fecha de la accion': auditoria.fecha_accion,
        })

    df = pd.DataFrame(data)


    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename="reporte_auditorias.xlsx"'

    with pd.ExcelWriter(response, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Reportes')

    return response  

#Comentarios
def reporte_comentarios(request):
    comentarios = Comentarios.objects.all()

    fecha_inicio = request.GET.get('fecha_inicio')
    fecha_fin = request.GET.get('fecha_fin')
    if fecha_inicio and fecha_fin:
        try:
            fecha_i = datetime.strptime(fecha_inicio, "%Y-%m-%d")
            fecha_f = datetime.strptime(fecha_fin, "%Y-%m-%d")
            comentarios = Comentarios.objects.filter(fecha__range=(fecha_i, fecha_f))
        except ValueError:
            pass         

  
    razon = request.GET.get('razon')
    if razon in ['pedido', 'mejora', 'restaurante', 'tecnico', 'producto']:
        comentarios = Comentarios.objects.filter(razon=razon)
        
    respuesta = request.GET.get('respuesta')
    if respuesta == "True":
        comentarios = Comentarios.objects.filter(respuesta=True)
    elif respuesta == "False":
        comentarios = Comentarios.objects.filter(respuesta=False)
        
    return render(request, 'REPORTES/reporte_comentarios.html', {
        'comentarios': comentarios,
    })
    
def generar_pdf_comentarios(request):
    comentarios = Comentarios.objects.all()

    fecha_inicio = request.GET.get('fecha_inicio')
    fecha_fin = request.GET.get('fecha_fin')
    if fecha_inicio and fecha_fin:
        try:
            fecha_i = datetime.strptime(fecha_inicio, "%Y-%m-%d")
            fecha_f = datetime.strptime(fecha_fin, "%Y-%m-%d")
            comentarios = Comentarios.objects.filter(fecha__range=(fecha_i, fecha_f))
        except ValueError:
            pass         


    razon = request.GET.get('razon')
    if razon in ['pedido', 'mejora', 'restaurante', 'tecnico', 'producto']:
        comentarios = Comentarios.objects.filter(razon=razon)
        
    respuesta = request.GET.get('respuesta')
    if respuesta == "True":
        comentarios = Comentarios.objects.filter(respuesta=True)
    elif respuesta == "False":
        comentarios = Comentarios.objects.filter(respuesta=False)

    template_path = 'REPORTES/reporte_comentarios_pdf.html'  
    context = {'comentarios': comentarios}
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="Comentarios.pdf"'
    
    template = get_template(template_path)
    html = template.render(context)

    pisa_status = pisa.CreatePDF(html, dest=response)
    if pisa_status.err:
        return HttpResponse('Hubo un error al generar el PDF', status=500)
    return response

def generar_excel_comentarios(request):
    comentarios = Comentarios.objects.all()

    fecha_inicio = request.GET.get('fecha_inicio')
    fecha_fin = request.GET.get('fecha_fin')
    if fecha_inicio and fecha_fin:
        try:
            fecha_i = datetime.strptime(fecha_inicio, "%Y-%m-%d")
            fecha_f = datetime.strptime(fecha_fin, "%Y-%m-%d")
            comentarios = Comentarios.objects.filter(fecha__range=(fecha_i, fecha_f))
        except ValueError:
            pass         

    
    razon = request.GET.get('razon')
    if razon in ['pedido', 'mejora', 'restaurante', 'tecnico', 'producto']:
        comentarios = Comentarios.objects.filter(razon=razon)
        
    respuesta = request.GET.get('respuesta')
    if respuesta == "True":
        comentarios = Comentarios.objects.filter(respuesta=True)
    elif respuesta == "False":
        comentarios = Comentarios.objects.filter(respuesta=False)
        
    data = []
    for comentario in comentarios:
        if comentario.respuesta:
            estado_respuesta = "Respondido"
        else:
            estado_respuesta = "No Respondido"
        
        data.append({
            'Usuario': comentario.usuario,
            'Razon': comentario.razon,
            'Tema': comentario.tema,
            'Fecha de Comentario': comentario.fecha,
            'Estado de Respuesta': estado_respuesta,
        })


    df = pd.DataFrame(data)


    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename="reporte_comentarios.xlsx"'

    with pd.ExcelWriter(response, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Reportes')

    return response    