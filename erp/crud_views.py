from django.shortcuts import render, redirect, get_object_or_404
from erp.models import *
from django.contrib.auth import login,logout
from .forms import *
from django.contrib import messages
from .emails_view import *
from django.contrib.auth.decorators import login_required, user_passes_test
from django.utils.decorators import method_decorator

@user_passes_test(lambda u: u.is_staff, login_url='/no-autorizado/', redirect_field_name=None)
@login_required
def home_crud(request):
    return render(request, 'CRUDS/CRUDS.html',{})

@user_passes_test(lambda u: u.is_staff, login_url='/no-autorizado/', redirect_field_name=None)
@login_required
def productos_crud(request):
    productos = Producto.objects.all()
    return render(request, 'CRUDS/CRUD_productos.html',{'prod':productos})

@user_passes_test(lambda u: u.is_staff, login_url='/no-autorizado/', redirect_field_name=None)
@login_required
def agregar_productos_crud(request):
    form = ProductosForm()
    if request.method == "POST":
        form = ProductosForm(request.POST, request.FILES)
        if form.is_valid():
            producto = form.save(commit=False)
            producto.save()
            return redirect('CRUD_productos')
    
    return render(request, 'CRUDS/CRUD_productos_insert.html', {'form':form})

@user_passes_test(lambda u: u.is_staff, login_url='/no-autorizado/', redirect_field_name=None)
@login_required
def seleccionar_productos_crud(request, id):
    prod = Producto.objects.get(id=id)
    return render(request, 'CRUDS/CRUD_productos_select.html', {'producto':prod})

@user_passes_test(lambda u: u.is_staff, login_url='/no-autorizado/', redirect_field_name=None)
@login_required
def editar_productos_crud(request, id):
    if request.method == 'POST':
        producto = get_object_or_404(Producto, id=id) 
        form = EditarProductosForm(request.POST, request.FILES, instance=producto)
        if form.is_valid():
            form.save()
            return redirect('CRUD_productos')
    else:
        form = EditarProductosForm(instance=Producto.objects.get(id=id))
        
    return render(request, 'CRUDS/CRUD_productos_update.html', {'form': form})


#Categoria
@user_passes_test(lambda u: u.is_staff, login_url='/no-autorizado/', redirect_field_name=None)
@login_required
def categoria_crud(request):
    s = Categoria.objects.all()
    return render(request, 'CRUDS/CRUD_categorias.html',{'cate':s})

@user_passes_test(lambda u: u.is_staff, login_url='/no-autorizado/', redirect_field_name=None)
@login_required
def agregar_categoria_crud(request):
    form = CategoriaForm()
    if request.method == "POST":
        form = CategoriaForm(request.POST, request.FILES)
        if form.is_valid():
            categoria = form.save(commit=False)
            categoria.save()
            return redirect('CRUD_categoria')
    
    return render(request, 'CRUDS/CRUD_categoria_insert.html', {'form':form})

@user_passes_test(lambda u: u.is_staff, login_url='/no-autorizado/', redirect_field_name=None)
@login_required
def editar_categoria_crud(request, id):
    if request.method == 'POST':
        categoria = get_object_or_404(Categoria, id=id) 
        form = EditarCategoriaForm(request.POST, request.FILES, instance=categoria)
        if form.is_valid():
            form.save()
            return redirect('CRUD_categoria')
    else:
        form = EditarCategoriaForm(instance=Categoria.objects.get(id=id))
        
    return render(request, 'CRUDS/CRUD_categoria_update.html', {'form': form})

@user_passes_test(lambda u: u.is_staff, login_url='/no-autorizado/', redirect_field_name=None)
@login_required
def seleccionar_categorias_crud(request, id):
    s = Categoria.objects.get(id=id)
    return render(request, 'CRUDS/CRUD_categoria_select.html', {'categoria':s})


#Restaurantes
@user_passes_test(lambda u: u.is_staff, login_url='/no-autorizado/', redirect_field_name=None)
@login_required
def restaurantes_crud(request):
    restaurantes = Restaurante.objects.all()
    return render(request, 'CRUDS/CRUD_restaurantes.html',{'rest':restaurantes})

@user_passes_test(lambda u: u.is_staff, login_url='/no-autorizado/', redirect_field_name=None)
@login_required
def agregar_restaurantes_crud(request):
    form = RestauranteForm()
    if request.method == "POST":
        form = RestauranteForm(request.POST, request.FILES)
        if form.is_valid():
            restaurante = form.save(commit=False)
            restaurante.save()
            return redirect('CRUD_restaurante')
    
    return render(request, 'CRUDS/CRUD_restaurante_insert.html', {'form':form})

@user_passes_test(lambda u: u.is_staff, login_url='/no-autorizado/', redirect_field_name=None)
@login_required
def seleccionar_restaurante_crud(request, id):
    rest = Restaurante.objects.get(id=id)
    return render(request, 'CRUDS/CRUD_restaurantes_select.html', {'restaurante':rest})

@user_passes_test(lambda u: u.is_staff, login_url='/no-autorizado/', redirect_field_name=None)
@login_required
def editar_restaurantes_crud(request, id):
    if request.method == 'POST':
        restaurante = get_object_or_404(Restaurante, id=id) 
        form = EditarRestauranteForm(request.POST, request.FILES, instance=restaurante)
        if form.is_valid():
            form.save()
            return redirect('CRUD_restaurante')
    else:
        form = EditarRestauranteForm(instance=Restaurante.objects.get(id=id))
        
    return render(request, 'CRUDS/CRUD_restaurantes_update.html', {'form': form})

#Usuario
@user_passes_test(lambda u: u.is_staff, login_url='/no-autorizado/', redirect_field_name=None)
@login_required
def UsuarioPerfil_crud(request, id):
    u = Usuario.objects.get(id=id)
    return render(request, 'CRUDS/CRUD_usuarioperfil.html', {'u':u})

@user_passes_test(lambda u: u.is_staff, login_url='/no-autorizado/', redirect_field_name=None)
@login_required
def usuarios_crud(request):
    u = Usuario.objects.all()
    return render(request, 'CRUDS/CRUD_usuarios.html',{'u':u})

@user_passes_test(lambda u: u.is_staff, login_url='/no-autorizado/', redirect_field_name=None)
@login_required
def crud_comentarios(request):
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
        return render(request, 'CRUDS/CRUD_comentarios.html', {'form':form})
   
@user_passes_test(lambda u: u.is_staff, login_url='/no-autorizado/', redirect_field_name=None)
@login_required
def crud_comentariospanel(request):
    c = Comentarios.objects.all()
    return render(request, 'CRUDS/CRUD_comentariosPanel.html', {'com':c})

@user_passes_test(lambda u: u.is_staff, login_url='/no-autorizado/', redirect_field_name=None)
@login_required
def crud_comentariospanelrespuesta(request, id):
    coment = Comentarios.objects.get(id=id)
    
    if request.method == "POST":
        enviar_correo_respuesta_comentario(request.POST['nombre'],request.POST['correo'],request.POST['titulo'],request.POST['mensaje'],request.POST['id'])
        messages.add_message(request, messages.SUCCESS, "Se envio la respuesta")
        return redirect('comentariospanel')
        
    return render(request, 'CRUDS/CRUD_comentariosRespuesta.html', {'c':coment})

@user_passes_test(lambda u: u.is_staff, login_url='/no-autorizado/', redirect_field_name=None)
@login_required
def crud_auditoria(request):
    aud = Auditoria.objects.all()
    return render(request, 'CRUDS/CRUD_auditorias.html', {'aud':aud})


def no_autorizado(request):
    return render(request, 'CRUDS/no_autorizado.html')

@user_passes_test(lambda u: u.is_staff, login_url='/no-autorizado/', redirect_field_name=None)
@login_required
def pagos_crud(request):
    pagos = Pago.objects.all()
    return render(request, 'CRUDS/CRUD_pagos.html', {'pagos':pagos})

@user_passes_test(lambda u: u.is_staff, login_url='/no-autorizado/', redirect_field_name=None)
@login_required
def inicio_crud(request):
    return render(request, 'CRUDS/inicio_admin.html', {})



