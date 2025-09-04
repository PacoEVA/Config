from erp.views import *
from django.urls import path
from .views import *
from django.conf import settings
from django.conf.urls.static import static
from .crud_views import *
from .reportes_view import *
from .estadistica_view import *
from .emails_view import *

urlpatterns = [
    path('', index, name='inicio'),
    path('registro/', registro_view, name='registro'),
    path('login/', CustomLoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', logout_view, name='logout'),
    path('miperfil/', UsuarioPerfil, name='perfilusuario'),
    path('perfil/editar/', editar_perfil, name='editar_perfil'),
    path('sobrenosotros/', sobre_nosotros, name='sobre_nosotros'),
    path('productos/', productos, name='productos'),
    path('restaurantes/', restaurantes, name='restaurante'),
    path('carrito/', carrito, name='carrito'),
    path('realizarpedido/', realizarpedido, name='realizarpedido'),
    path('pedidos/', pedidos, name='pedidos'),
    path('SELpedido/<int:id>', selpedido, name='selpedido'),
    path('cancelar/<int:pedido_id>', cancelar, name='cancelar'),
    path('enviar_correo/',enviar_correo_personalizado , name='EC'),
    path('enviar_correo_delivery/',enviar_correo_delivery , name='ECD'),
    path('comentarios/', comentarios, name='comentarios'),
    path('enviar_correo_respuesta_comentario/', enviar_correo_respuesta_comentario, name='ECRC'),
    path('editar_pedido/<int:id>', editar_pedido, name='editar_pedido'),
    path('retaurante_detalle/<int:id>', restaurante_detalle, name="restaurante_detalle"),
    path('categorias/', categorias, name='categorias'),
    path('no-autorizado/', no_autorizado, name='no_autorizado'),
    
    
    #CRUDS
    path('inicio_cruds', inicio_crud, name="inicio_crud"),
    path('CRUDS/', home_crud, name="cruds"),
    path('CRUDS/pedido_seleccionado/<int:id>', selpedido, name='CRUDS_selpedido'),
    path('CRUDS/pagos', pagos_crud, name='pagos_crud'),
        
    #crud productos
    path('CRUDS/productos', productos_crud, name='CRUD_productos'),
    path('CRUDS/productos_insert', agregar_productos_crud, name='CRUD_agregar_producto'),
    path('CRUDS/productos_select/<int:id>', seleccionar_productos_crud, name='CRUD_ver_producto'),
    path('CRUDS/productos_update/<int:id>', editar_productos_crud, name='CRUD_editar_producto'),
    
    #crud categoria
    path('CRUDS/categorias', categoria_crud, name='CRUD_categoria'),
    path('CRUDS/categoria_insert', agregar_categoria_crud, name='CRUD_agregar_categoria'),
    path('CRUDS/categoria_update/<int:id>', editar_categoria_crud, name='CRUD_editar_categoria'),
    path('CRUDS/categoria_select/<int:id>', seleccionar_categorias_crud, name='CRUD_select_categoria'),
    
    #crud restaurante
    path('CRUDS/restaurantes', restaurantes_crud, name='CRUD_restaurante'),
    path('CRUDS/restaurante_insert', agregar_restaurantes_crud, name='CRUD_agregar_restaurante'),
    path('CRUDS/restaurante_update/<int:id>', editar_restaurantes_crud, name='CRUD_editar_restaurante'),
    path('CRUDS/restaurante_select/<int:id>', seleccionar_restaurante_crud, name='CRUD_select_restaurante'),
    
    #crud usuario
    path('CRUDS/usuarios', usuarios_crud, name='CRUD_usuario'),
    path('CRUDS/ver_usuario/<int:id>', UsuarioPerfil_crud, name='CRUD_ver_usuario'),
    
    #Reportes
    path('reporte/', index_reportes, name='reporte'),
    
    #Pedidos
    path('reporte_de_pedidos/', reporte_pedidos_completados, name='reporte_pago'),
    path('reporte_de_pedidos_pdf/', generar_pdf_pedidos, name='generar_pdf_pedidos'),
    path('reporte_de_pedidos_excel/', generar_excel_pedidos, name='generar_excel_pedidos'),
    
    #Productos
    path('reporte_de_productos/', reporte_productos, name='reporte_productos'),
    path('reporte_de_productos_pdf/', generar_pdf_productos, name='generar_pdf_productos'),
    path('reporte_de_productos_excel/', generar_excel_productos, name='generar_excel_productos'),
    
    #Usuarios
    path('reporte_de_usuarios/', reporte_usuarios, name='reporte_usuarios'),
    path('reporte_de_usuarios_pdf/', generar_pdf_usuarios, name='generar_pdf_usuarios'),
    path('reporte_de_usuarios_excel/', generar_excel_usuarios, name='generar_excel_usuarios'),
    
    #Pagos
    path('reporte_de_pagos/', reporte_pagos, name='reporte_pagos'),
    path('reporte_de_pagos_pdf/', generar_pdf_pagos, name='generar_pdf_pagos'),
    path('reporte_de_pagos_excel/', generar_excel_pagos, name='generar_excel_pagos'),
    
    #Categorias
    path('reporte_de_categorias/', reporte_categorias, name='reporte_categorias'),
    path('reporte_de_categorias_pdf/', generar_pdf_categorias, name='generar_pdf_categorias'),
    path('reporte_de_categorias_excel/', generar_excel_categorias, name='generar_excel_categorias'),
    
    #Restaurantes
    path('reporte_de_restaurantes/', reporte_restaurantes, name='reporte_restaurantes'),
    path('reporte_de_restaurantes_pdf/', generar_pdf_restaurantes, name='generar_pdf_restaurantes'),
    path('reporte_de_restaurantes_excel/', generar_excel_restaurantes, name='generar_excel_restaurantes'),
    
    #Auditorias
    path('reporte_de_auditorias/', reporte_auditorias, name='reporte_auditorias'),
    path('reporte_de_auditorias_pdf/', generar_pdf_auditorias, name='generar_pdf_auditorias'),
    path('reporte_de_auditorias_excel/', generar_excel_auditorias, name='generar_excel_auditorias'),
    
    #Comentarios
    path('reporte_de_comentarios/', reporte_comentarios, name='reporte_comentarios'),
    path('reporte_de_comentarios_pdf/', generar_pdf_comentarios, name='generar_pdf_comentarios'),
    path('reporte_de_comentarios_excel/', generar_excel_comentarios, name='generar_excel_comentarios'),
    
    
    #Crud Comentarios
    path('comentarios_panel/', crud_comentariospanel, name='comentariospanel'),
    path('comentarios_panel_respuesta/<int:id>', crud_comentariospanelrespuesta, name='comentariosrespuesta'),
    
    path('auditorias/', crud_auditoria, name="auditorias"),
    
    #Estadisticas
    path('estadisticas/', estadistica, name='estadistica')
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)