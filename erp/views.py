from django.shortcuts import render, redirect, get_object_or_404
from erp.models import *
from django.contrib.auth import login,logout
from .forms import *
from django.contrib.auth.views import LoginView
from django.contrib.auth.decorators import login_required
import json
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings
from django.contrib import messages
from .emails_view import *
from django.utils import timezone
import folium





# Vista de inicio
@login_required
def index(request):
    if request.user.is_staff:
        print('asd')
        return redirect('inicio_crud')
    
    return render(request, 'inicio.html', {})


def registro_view(request):
    form = RegistroForm()


    centro_mapa = [18.911500, -70.378400]


    limites_rep_dom = [
        [17.5209, -74.1758],  
        [20.0833, -68.3129]   
    ]


    mapa = folium.Map(
        location=centro_mapa,
        zoom_start=9,  
        min_zoom=8,
        max_zoom=18,
        max_bounds=True,  
        min_lat=limites_rep_dom[0][0],
        max_lat=limites_rep_dom[1][0],
        min_lon=limites_rep_dom[0][1],
        max_lon=limites_rep_dom[1][1]
    )

    mapa.add_child(folium.LatLngPopup())  
    map_html = mapa._repr_html_()
    
    
    if request.method == 'POST':
        form = RegistroForm(request.POST, request.FILES)
        if form.is_valid():
            usuario = form.save()
            login(request, usuario)
            return redirect('login')
        else:
            return render(request, 'registro.html', {
                'form': form,
                'map': map_html  
            })
    

    return render(request, 'registro.html', {'form': form, 'map': map_html})


def logout_view(request):
    logout(request)
    return redirect('login')


class CustomLoginView(LoginView):
    template_name = 'login.html'
    
    def form_valid(self, form):
        response = super().form_valid(form)
        if self.request.user.is_staff:
            return redirect('inicio_crud')
        return response

    
    def get_success_url(self):
        return '/'
    

@login_required
def UsuarioPerfil(request):
    pedido = Pedido.objects.filter(usuario=request.user).count()
    return render(request, 'PerfilUsuario.html', {'pedido':pedido})

@login_required
def editar_perfil(request):
    if request.method == 'POST':
        form = EditarPerfilForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            return redirect('perfilusuario')
    else:
        form = EditarPerfilForm(instance=request.user)
    return render(request, 'editarperfil.html', {'form': form})


def sobre_nosotros(request):
    return render(request, 'sobre_nosotros.html', {})


def carrito(request):
    centro_mapa = [19.45, -70.7]  # Coordenadas centrales (ajusta según tu necesidad)
    limites_rep_dom = [
        [17.5209, -74.1758],  # Suroeste
        [20.0833, -68.3129]   # Noreste
    ]

    mapa = folium.Map(
        location=centro_mapa,
        zoom_start=9,
        min_zoom=8,
        max_zoom=18,
        max_bounds=True
    )

    mapa.add_child(folium.LatLngPopup())  # Captura clics para obtener latitud y longitud
    map_html = mapa._repr_html_()

    return render(request, 'carrito.html', {'map': map_html})

@login_required
def pedidos(request):
    if request.user.is_staff:
        pedidos = Pedido.objects.all()
        return render(request, 'CRUDS/CRUD_pedidos.html', {'pedido':pedidos})
    else:
        pedidos = Pedido.objects.filter(usuario=request.user)
        return render(request, 'pedidos_usuario.html', {'pedido':pedidos})
    
def productos(request):
    producto = Producto.objects.all()
    
    if request.GET.get('q'):
        q = request.GET.get('q')
        rest = Producto.objects.filter(nombre__icontains=q, estado=True)
        return render(request, 'productos.html', {'producto':rest})
    
    return render(request, 'productos.html', {'producto':producto})

def cancelar(request, pedido_id=None):
    if pedido_id != None:
        pedido = get_object_or_404(Pedido, id=pedido_id, usuario_id=request.user.id)
        pedido.estado = 'cancelado'
        pedido.save()
        return redirect('selpedido', id=pedido_id)

def comentarios(request):
    if request.method == "POST":
        form = ComentariosForm(request.POST)
        if form.is_valid():
            comentario = form.save(commit=False)
            comentario.usuario = request.user
            comentario.save()
            messages.add_message(request, messages.SUCCESS, "Tu comentario se envio correctamente")
            return redirect('comentarios')
    else:   
        form = ComentariosForm()
        return render(request, 'comentarios.html', {'form':form})
   
 
def comentariospanel(request):
    c = Comentarios.objects.all()
    return render(request, 'comentariosPanel.html', {'com':c})


    
def selpedido(request, id):
    pedido = Pedido.objects.prefetch_related('Restaurante','producto').get(id=id)
    form = Pedidos()
    if request.method == "POST":
        form = Pedidos(request.POST, instance = pedido)
        if form.is_valid():
            if(request.POST['estado'] == 'completado'):
                Productos_Pedido = Pedidoproducto.objects.filter(pedido=pedido)
                for item in Productos_Pedido:
                    producto = Producto.objects.get(id=item.producto.id)
                    if producto.cantidad < item.cantidad:
                        messages.add_message(request, messages.ERROR, f"El producto:{producto.nombre} no tiene la cantidad solicita, favor de cancelar el pedido y notificar al cliente")
                        return redirect(request.get_full_path())
            
            elif(request.POST['estado'] == 'cancelado'):
                enviar_correo_cancelar(request.POST['id'])
            
            form.save()
            return redirect(request.get_full_path())
        
    if request.user.is_staff:
        return render(request, 'CRUDS/CRUD_selpedido.html', {'sp':pedido, 'form':form})
    else:
        return render(request, 'selpedido.html', {'sp':pedido, 'form':form})

       
def comentariospanelrespuesta(request, id):
    coment = Comentarios.objects.get(id=id)
    
    if request.method == "POST":
        enviar_correo_respuesta_comentario(request.POST['nombre'],request.POST['correo'],request.POST['titulo'],request.POST['mensaje'],request.POST['id'])
        messages.add_message(request, messages.SUCCESS, "Se envio la respuesta")
        return redirect('comentariospanel')
        
    return render(request, 'comentariosRespuesta.html', {'c':coment})


def auditoria_listado(request):
    auditorias = Auditoria.objects.all()
    return render(request, "auditorias.html", {'aud':auditorias})

def editar_pedido(request, id):
    pedido = Pedido.objects.get(id=id)
    form = PedidosForm(instance=pedido)
    if request.method == "POST":
        if pedido.estado != 'completado':
            form = PedidosForm(request.POST, instance=pedido)
            if form.is_valid():
                form.save()
                messages.add_message(request, messages.INFO, "Tu pedido a sido actualizado")
                return redirect('selpedido', id)
                
    
    
    return render(request, 'editar_pedido.html', {'form':form})
    
def restaurantes(request):
    rest = Restaurante.objects.filter(estado='a')
    hora_actual = timezone.localtime()
    
    if request.GET.get('q'):
        q = request.GET.get('q')
        rest = Restaurante.objects.filter(nombre__icontains=q, estado='a')
        return render(request, 'restaurantes.html', {'restaurantes':rest, 'hora_actual':hora_actual})
    
    return render(request, 'restaurantes.html', {'restaurantes':rest, 'hora_actual':hora_actual})

def restaurante_detalle(request, id):
    rest = Restaurante.objects.get(id=id)
    cate = Categoria.objects.filter(estado='a').prefetch_related('producto_set')

    
    return render(request, 'restaurante_detalle.html', {'restaurant':rest, 'categorias':cate})

def categorias(request):
    catg = Categoria.objects.all()
    hora_actual = timezone.localtime()
    
    if request.GET.get('q'):
        q = request.GET.get('q')
        rest = Categoria.objects.filter(nombre__icontains=q, estado='a')
        return render(request, 'categorias.html', {'categorias':rest, 'hora_actual':hora_actual})
    
    return render(request, 'categorias.html', {'categorias':catg, 'hora_actual':hora_actual})

def handler404(request,exception):
    return render(request, '404.html', status=404)

def handler500(request):
    return render(request, '500.html', status=500)

def handler403(request,exception):
    return render(request, 'no_autorizado.html', status=403)

@login_required
@csrf_exempt 
def realizarpedido(request):
    if request.method != 'POST':
        return JsonResponse({"error": "Método no permitido"}, status=405)
    
    try:
        data = json.loads(request.body)
    except Exception as e:
        return JsonResponse({"error": "JSON inválido: " + str(e)}, status=400)
    
    
    productos_data = data.get("productos", [])
    if not productos_data:
        return JsonResponse({"error": "El carrito está vacío"}, status=400)
    
   
    producto_ids = [item.get("id") for item in productos_data if item.get("id")]
    if not producto_ids:
        return JsonResponse({"error": "No se encontraron IDs de productos válidos"}, status=400)
    

    productos = Producto.objects.filter(id__in=producto_ids)
    if len(productos) != len(producto_ids):
        return JsonResponse({"error": "Uno o más productos no fueron encontrados"}, status=400)
    
    for item in productos_data:
        producto_id = int(item.get("id")) 
        cantidad = item.get("cantidad", 1)
 
    
    for producto in productos:
        if cantidad > producto.cantidad:
            return JsonResponse({'info': f'Hola, El producto {producto.nombre}  no tiene la cantidad suficiente para lo que solicitaste', 'pedido_id': ''})
    
    
    restaurantes = set([producto.restaurante_id for producto in productos])
    

    total = data.get("total")
    if total is None:
        return JsonResponse({"error": "El total no fue proporcionado"}, status=400)
    

    itbis = data.get("itbis")
    if itbis is None:
        return JsonResponse({"error": "El ITBIS no fue proporcionado"}, status=400)
    
    subtotal = data.get("subtotal")
    if subtotal is None:
        return JsonResponse({"error": "El subtotal no fue proporcionado"}, status=400)
    
    opciones = data.get("opciones")
    if opciones is None:
        return JsonResponse({"error": "Las opciones no fueron proporcionadas"}, status=400)
    
    if opciones[0] == 'guardada':
        usu = Usuario.objects.get(id=request.user.id)
        direccion = [usu.direccion]
        
    else:
        usu = Usuario.objects.get(id=request.user.id)
        usu.lat = opciones[1]
        usu.log = opciones[2]
        usu.direccion = opciones[0]
        usu.save()
        direccion = [opciones[0]]
    
     


    pedido = Pedido.objects.create(
        usuario=request.user,
        estado='pendiente',
        direccion=direccion[0],
        total=total,
        itbis=itbis,
        subtotal=subtotal,
        detalles=data.get("detalles", ""),
        metodo_pago=data.get("metodo_pago", "efectivo")
    )
    
    for item in productos_data:
        producto_id = int(item.get("id")) 
        cantidad = item.get("cantidad", 1)  
    
    
    for producto in productos:
        if producto:
            Pedidoproducto.objects.create(
                pedido=pedido,
                producto=producto,
                cantidad=cantidad
            )
            print(f"Producto {producto_id} agregado al pedido.")
        else:
            print(f"Producto con ID {producto_id} no encontrado.")

    
    
    pedido.Restaurante.set(restaurantes)
    enviar_correo_confirmacion_pedido(request.user,request.user.correo, pedido)
    return JsonResponse({'mensaje': f'Hola, Pedido realizado exitosamente {pedido.id}', 'pedido_id': pedido.id})

@login_required
@csrf_exempt
def prueba(request):
    
    try:
        data = json.loads(request.body)
    except Exception as e:
        return JsonResponse({"error": "JSON inválido: " + str(e)}, status=400)
    
    opciones = data.get("opciones")
    if opciones is None:
        return JsonResponse({"error": "Las opciones no fueron proporcionadas"}, status=400)
    
    
    
    return JsonResponse({'mensaje': 'Revisa la consola para ver los datos recibidos'})

