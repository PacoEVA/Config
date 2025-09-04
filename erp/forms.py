from django import forms
from .models import *
from django.contrib.auth import get_user_model
from django.shortcuts import render

class RegistroForm(forms.ModelForm):
    contraseña = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = Usuario
        fields = ['nombre', 'apellido', 'nombre_de_usuario', 'correo', 'contraseña', 'direccion', 'ciudad', 'casa_apto', 'telefono', 'imagen', 'lat', 'log']
        widgets = {
            'lat': forms.TextInput(attrs={'id': 'id_lat', 'readonly': 'readonly', 'required': 'required', 'value': ''}),
            'log': forms.TextInput(attrs={'id': 'id_log', 'readonly': 'readonly', 'required': 'required', 'value': ''}),
            'telefono': forms.TextInput(attrs={
                'minlength': '10',
                'required': 'required',
                'pattern': '\d+',
                'title': 'Solo números'
            }),
            'nombre': forms.TextInput(attrs={
                'minlength': '3',
                'required': 'required',
                'pattern': '[A-Za-zÁÉÍÓÚÑáéíóúñ\s]+',
                'title': 'Solo letras y espacios'
            }),
            'apellido': forms.TextInput(attrs={
                'minlength': '3',
                'required': 'required',
                'pattern': '[A-Za-zÁÉÍÓÚÑáéíóúñ\s]+',
                'title': 'Solo letras y espacios'
            }),
            'nombre_de_usuario': forms.TextInput(attrs={'minlength': '4','required': 'required'}),
            'contraseña': forms.TextInput(attrs={'minlength': '8','required': 'required'}),
            }

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['contraseña'])
        if commit:
            user.save()
        return user
    
User = get_user_model()

class EditarPerfilForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['nombre', 'apellido', 'nombre_de_usuario', 'correo', 'direccion', 'ciudad', 'casa_apto', 'telefono', 'imagen']

class Pedidos(forms.ModelForm):
    class Meta:
        model = Pedido
        fields = ['estado']
        widgets = {
            'estado': forms.Select(attrs={'id': 'estado-pedido'}),
        }

class ComentariosForm(forms.ModelForm):
    class Meta:
        model = Comentarios
        fields = ['razon','tema','descripcion']
        
class ProductosForm(forms.ModelForm):
    class Meta:
        model = Producto
        exclude = ['estado','fecha_ingreso']
        
        
class EditarProductosForm(forms.ModelForm):
    class Meta:
        model = Producto
        exclude = ['fecha_ingreso']

class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        exclude = ['estado','fecha_creada']

class EditarCategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        exclude = ['fecha_creada']
        
class RestauranteForm(forms.ModelForm):
    class Meta:
        model = Restaurante
        exclude = ['estado','fecha_de_creacion']
        widgets = {
            'horario_apertura': forms.TimeInput(attrs={'type': 'time'}),
            'horario_cierre': forms.TimeInput(attrs={'type': 'time'}),
        }

class EditarRestauranteForm(forms.ModelForm):
    class Meta:
        model = Restaurante
        exclude = ['fecha_de_creacion']
        widgets = {
            'horario_apertura': forms.TimeInput(attrs={'type': 'time'}),
            'horario_cierre': forms.TimeInput(attrs={'type': 'time'}),
        }
        
class PedidosForm(forms.ModelForm):
    class Meta:
        model = Pedido
        fields = ['direccion','detalles']
        


