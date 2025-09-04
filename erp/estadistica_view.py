from django.shortcuts import render, redirect, get_object_or_404
from erp.models import *
from django.contrib.auth import login,logout
from .forms import *
from django.contrib import messages




def estadistica(request):
    if request.method == "POST":
        tabla = request.POST.get('tabla','')
        tipo = request.POST.get('tipo','')
        print(request.POST)        
        if tabla == 'erp_pedido':
            tabla = 'pedido'
            campo = request.POST.get('SELcampo','')
            if campo == 'cliente':
                data = Usuario.objects.raw("SELECT MIN(p.id) AS id, u.nombre AS label, COUNT(p.id) AS cantidad FROM erp_pedido p JOIN erp_usuario u ON p.usuario_id = u.id GROUP BY u.id, u.nombre")
                tipo = request.POST.get('tipo','')
                mensaje = 'clientes'
                return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
            
            elif campo == 'restaurante':
                data = Restaurante.objects.raw('SELECT r.id AS id, r.nombre AS label, COUNT(pr.pedido_id) AS cantidad FROM erp_restaurante AS r LEFT JOIN "erp_pedido_Restaurante" AS pr ON r.id = pr.restaurante_id GROUP BY r.id, r.nombre ORDER BY cantidad DESC;')
                tipo = request.POST.get('tipo','')
                mensaje = 'restaurantes'
                return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
            
            elif campo == 'fecha_pedido':
                if request.POST.get('filtro_fecha_pedido') == 'antes':
                     sql = "SELECT MIN(id) AS id, fecha_ingreso AS label, COUNT(*) AS cantidad FROM erp_pedido WHERE fecha_ingreso < %s GROUP BY fecha_ingreso ORDER BY fecha_ingreso;"
                     para = request.POST.get('fecha_valor','')
                     data = Pedido.objects.raw(sql,[para])
                     mensaje = 'antes de la fecha: ' + para
                     return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                 
                elif request.POST.get('filtro_fecha_pedido') == 'despues':
                     sql = "SELECT MIN(id) AS id, fecha_ingreso AS label, COUNT(*) AS cantidad FROM erp_pedido WHERE fecha_ingreso > %s GROUP BY fecha_ingreso ORDER BY fecha_ingreso;"
                     para = request.POST.get('fecha_valor','')
                     data = Pedido.objects.raw(sql,[para])
                     mensaje = 'despues de la fecha: ' + para
                     return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                 
                else:
                     sql = "SELECT MIN(id) AS id, fecha_ingreso AS label, COUNT(*) AS cantidad FROM erp_pedido WHERE fecha_ingreso BETWEEN %s AND %s GROUP BY fecha_ingreso ORDER BY fecha_ingreso;"
                     para1 = request.POST.get('filtro_fecha_pedido_inicio','')
                     para2 = request.POST.get('filtro_fecha_pedido_fin','')
                     data = Pedido.objects.raw(sql,[para1,para2])
                     mensaje = 'entre de la fecha: ' + para1 + ' y ' + para2
                     return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                 
            elif campo == 'estado':
                data = Pedido.objects.raw("SELECT MIN(id) AS id, estado AS label, COUNT(*) AS cantidad FROM erp_pedido GROUP BY estado")
                mensaje = 'estados'
                return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
            
            elif campo == 'total':
                if request.POST.get('filtro_total') == 'menor':
                    sql = "SELECT MIN(id) AS id, total AS label, COUNT(*) AS cantidad FROM erp_pedido WHERE total < %s  GROUP BY total ORDER BY total;"
                    para = request.POST.get('filtro_valor','')
                    data = Pedido.objects.raw(sql,[para])
                    mensaje = 'total menor a: ' + para
                    return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                
                elif request.POST.get('filtro_total') == 'mayor': 
                    sql = "SELECT MIN(id) AS id, total AS label, COUNT(*) AS cantidad FROM erp_pedido WHERE total > %s  GROUP BY total ORDER BY total;"
                    para = request.POST.get('filtro_valor','')
                    data = Pedido.objects.raw(sql,[para])
                    mensaje = 'total mayor a: ' + para
                    return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                
                elif request.POST.get('filtro_total') == 'entre':
                    sql = "SELECT MIN(id) AS id, total AS label, COUNT(*) AS cantidad FROM erp_pedido WHERE total BETWEEN %s AND %s  GROUP BY total ORDER BY total;"
                    para1 = request.POST.get('filtro_total_min','')
                    para2 = request.POST.get('filtro_total_max','')
                    data = Pedido.objects.raw(sql,[para1,para2])
                    mensaje = 'total entre a: ' + para1 + ' y ' + para2
                    return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                
                elif request.POST.get('filtro_total') == 'igual':
                    sql = "SELECT MIN(id) AS id, estado AS label, COUNT(*) AS cantidad FROM erp_pedido WHERE total = %s  GROUP BY estado ORDER BY estado;"
                    para = request.POST.get('filtro_valor','')
                    data = Pedido.objects.raw(sql,[para])
                    mensaje = 'total igual a: ' + para
                    return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                    
            elif campo == 'metodo_pago':
                data = Pedido.objects.raw("SELECT MIN(id) AS id, metodo_pago AS label, COUNT(*) AS cantidad FROM erp_pedido GROUP BY metodo_pago")
                mensaje = 'metodos de pago'
                return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
        
        elif tabla == 'erp_producto':
            tabla = 'producto'
            campo = request.POST.get('SELcampo','')
            if campo == 'precio':
                if request.POST.get('filtro_precio_stock') == 'menor':
                    sql = "SELECT MIN(id) AS id, nombre AS label, COUNT(*) AS cantidad FROM erp_producto WHERE precio < %s  GROUP BY nombre ORDER BY nombre;"
                    para = request.POST.get('filtro_precio','')
                    data = Producto.objects.raw(sql,[para])
                    mensaje = 'precio menor a: ' + para
                    return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                
                elif request.POST.get('filtro_precio_stock') == 'mayor': 
                    sql = "SELECT MIN(id) AS id, nombre AS label, COUNT(*) AS cantidad FROM erp_producto WHERE precio > %s  GROUP BY nombre ORDER BY nombre;"
                    para = request.POST.get('filtro_precio','')
                    data = Producto.objects.raw(sql,[para])
                    mensaje = 'precio mayor a: ' + para
                    return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                
                elif request.POST.get('filtro_precio_stock') == 'entre':
                    sql = "SELECT MIN(id) AS id, nombre AS label, COUNT(*) AS cantidad FROM erp_producto WHERE precio BETWEEN %s AND %s  GROUP BY nombre ORDER BY nombre;"
                    para1 = request.POST.get('filtro_precio_min','')
                    para2 = request.POST.get('filtro_precio_max','')
                    data = Producto.objects.raw(sql,[para1,para2])
                    mensaje = 'precio entre a: ' + para1 + ' y ' + para2
                    return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                
                elif request.POST.get('filtro_precio_stock') == 'igual':
                    sql = "SELECT MIN(id) AS id, estado AS label, COUNT(*) AS cantidad FROM erp_producto WHERE precio = %s  GROUP BY estado ORDER BY estado;"
                    para = request.POST.get('valor','')
                    data = Pedido.objects.raw(sql,[para])
                    mensaje = 'precio igual a: ' + para
                    return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                
            elif campo == 'categoria':
                sql = "SELECT c.id, c.nombre AS label, COUNT(p.id) AS cantidad FROM erp_categoria AS c LEFT JOIN erp_producto AS p ON c.id = p.categoria_id GROUP BY c.id, c.nombre ORDER BY cantidad DESC;"
                data = Categoria.objects.raw(sql)
                mensaje = 'por categoria'
                return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
            
            elif campo == 'stock':
                if request.POST.get('filtro_precio_stock') == 'menor':
                    sql = "SELECT MIN(id) AS id, nombre AS label,  COUNT(*) AS cantidad FROM erp_producto WHERE cantidad < %s  GROUP BY nombre ORDER BY nombre;"
                    para = request.POST.get('valor','')
                    data = Producto.objects.raw(sql,[para])
                    mensaje = 'stock menor a: ' + para
                    return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                
                elif request.POST.get('filtro_precio_stock') == 'mayor': 
                    sql = "SELECT MIN(id) AS id, nombre AS label, COUNT(*) AS cantidad FROM erp_producto WHERE cantidad > %s  GROUP BY nombre ORDER BY nombre;"
                    para = request.POST.get('valor','')
                    data = Producto.objects.raw(sql,[para])
                    mensaje = 'stock mayor a: ' + para
                    return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                
                elif request.POST.get('filtro_precio_stock') == 'entre':
                    sql = "SELECT MIN(id) AS id, nombre AS label, COUNT(*) AS cantidad FROM erp_producto WHERE cantidad BETWEEN %s AND %s  GROUP BY nombre ORDER BY nombre;"
                    para1 = request.POST.get('filtro_precio_min','')
                    para2 = request.POST.get('filtro_precio_max','')
                    data = Producto.objects.raw(sql,[para1,para2])
                    mensaje = 'stock entre a: ' + para1 + ' y ' + para2
                    return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                
                elif request.POST.get('filtro_precio_stock') == 'igual':
                    sql = "SELECT MIN(id) AS id, nombre AS label, COUNT(*) AS cantidad FROM erp_producto WHERE cantidad = %s  GROUP BY estado ORDER BY estado;"
                    para = request.POST.get('valor','')
                    data = Pedido.objects.raw(sql,[para])
                    mensaje = 'stock igual a: ' + para
                    return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
            
            elif campo == 'fecha_creacion':
                sql = "SELECT MIN(id) AS id, fecha_ingreso AS label, COUNT(*) AS cantidad FROM erp_producto WHERE fecha_ingreso BETWEEN %s AND %s GROUP BY fecha_ingreso ORDER BY fecha_ingreso;"
                para1 = request.POST.get('filtro_fecha_creacion_inicio','')
                para2 = request.POST.get('filtro_fecha_creacion_fin','')
                data = Producto.objects.raw(sql,[para1,para2])
                mensaje = 'entre de la fecha: ' + para1 + ' y ' + para2
                return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                
        elif tabla == 'erp_usuario':
            tabla = 'usuario'
            campo = request.POST.get('usuarioCampo','')
            if campo == 'fecha_de_ingreso':
                if request.POST.get('fecha_inicio') and request.POST.get('fecha_fin'):
                     sql = "SELECT MIN(id) AS id, fecha_de_ingreso AS label, COUNT(*) AS cantidad FROM erp_usuario WHERE fecha_de_ingreso BETWEEN %s AND %s GROUP BY fecha_de_ingreso ORDER BY fecha_de_ingreso;"
                     para1 = request.POST.get('fecha_inicio','')
                     para2 = request.POST.get('fecha_fin','')
                     data = Usuario.objects.raw(sql,[para1,para2])
                     mensaje = 'Entre las fecha: ' + para1 + ' y ' + para2
                     return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
            
            elif campo == 'ciudad':
                if request.POST.get('ciudad'):
                    sql = "SELECT MIN(id) AS id, ciudad AS label, COUNT(*) AS cantidad FROM erp_usuario WHERE ciudad = %s GROUP BY ciudad ORDER BY ciudad;"
                    para = request.POST.get('ciudad','')
                    data = Usuario.objects.raw(sql,[para])
                    mensaje = 'Ciudad: ' + para
                    return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                
            elif campo == 'casa_apto':
                    sql = "SELECT MIN(id) AS id, casa_apto AS label, COUNT(*) AS cantidad FROM erp_usuario GROUP BY casa_apto ORDER BY casa_apto;"
                    para = request.POST.get('casa','')
                    data = Usuario.objects.raw(sql,[para])
                    mensaje = 'Casa: ' + para
                    return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                
            elif campo == 'verificacion':
                    sql = "SELECT MIN(id) AS id, verificacion AS label, COUNT(*) AS cantidad FROM erp_usuario GROUP BY verificacion ORDER BY verificacion;"
                    para = request.POST.get('casa','')
                    data = Usuario.objects.raw(sql,[para])
                    mensaje = 'Casa: ' + para
                    return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
            
        
        elif tabla == 'erp_pago':
            tabla = 'pago'
            campo = request.POST.get('pagoCampo','')
            if campo == 'total':
                if request.POST.get('filtro_pago') == 'menor':
                    sql = "SELECT MIN(id) AS id, total AS label, COUNT(*) AS cantidad FROM erp_pago WHERE total < %s  GROUP BY total ORDER BY total;"
                    para = request.POST.get('valor','')
                    data = Pago.objects.raw(sql,[para])
                    mensaje = 'total menor a: ' + para
                    return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                
                elif request.POST.get('filtro_pago') == 'mayor': 
                    sql = "SELECT MIN(id) AS id, total AS label, COUNT(*) AS cantidad FROM erp_pago WHERE total > %s  GROUP BY total ORDER BY total;"
                    para = request.POST.get('valor','')
                    data = Pago.objects.raw(sql,[para])
                    mensaje = 'total mayor a: ' + para
                    return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                
                elif request.POST.get('filtro_pago') == 'total':
                    sql = "SELECT MIN(id) AS id, total AS label, COUNT(*) AS cantidad FROM erp_pago GROUP BY total ORDER BY total;"
                    data = Pago.objects.raw(sql)
                    mensaje = 'Por Totales'
                    return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                
                elif request.POST.get('filtro_pago') == 'entre':
                    sql = "SELECT MIN(id) AS id, total AS label, COUNT(*) AS cantidad FROM erp_pago WHERE total BETWEEN %s AND %s GROUP BY total ORDER BY total;"
                    para1 = request.POST.get('valor_minimo','')
                    para2 = request.POST.get('valor_maximo','')
                    data = Pago.objects.raw(sql,[para1,para2])
                    mensaje = 'Entre el total: ' + para1 + ' y ' + para2
                    return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                    
            
            elif campo == 'itbis':
                if request.POST.get('filtro_pago') == 'menor':
                    sql = "SELECT MIN(id) AS id, itbis AS label, COUNT(*) AS cantidad FROM erp_pago WHERE itbis < %s  GROUP BY itbis ORDER BY itbis;"
                    para = request.POST.get('valor','')
                    data = Pago.objects.raw(sql,[para])
                    mensaje = 'itbis menor a: ' + para
                    return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                
                elif request.POST.get('filtro_pago') == 'mayor': 
                    sql = "SELECT MIN(id) AS id, itbis AS label, COUNT(*) AS cantidad FROM erp_pago WHERE itbis > %s  GROUP BY itbis ORDER BY itbis;"
                    para = request.POST.get('valor','')
                    data = Pago.objects.raw(sql,[para])
                    mensaje = 'itbis mayor a: ' + para
                    return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                
                elif request.POST.get('filtro_pago') == 'total':
                    sql = "SELECT MIN(id) AS id, itbis AS label, COUNT(*) AS cantidad FROM erp_pago GROUP BY itbis ORDER BY itbis;"
                    data = Pago.objects.raw(sql)
                    mensaje = 'Por Totales'
                    return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                
                elif request.POST.get('filtro_pago') == 'entre':
                    sql = "SELECT MIN(id) AS id, itbis AS label, COUNT(*) AS cantidad FROM erp_pago WHERE itbis BETWEEN %s AND %s GROUP BY itbis ORDER BY itbis;"
                    para1 = request.POST.get('valor_minimo','')
                    para2 = request.POST.get('valor_maximo','')
                    data = Pago.objects.raw(sql,[para1,para2])
                    mensaje = 'Entre los itbis: ' + para1 + ' y ' + para2
                    return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                
            elif campo == 'subtotal':
                if request.POST.get('filtro_pago') == 'menor':
                    sql = "SELECT MIN(id) AS id, subtotal AS label, COUNT(*) AS cantidad FROM erp_pago WHERE subtotal < %s  GROUP BY subtotal ORDER BY subtotal;"
                    para = request.POST.get('valor','')
                    data = Pago.objects.raw(sql,[para])
                    mensaje = 'subtotal menor a: ' + para
                    return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                
                elif request.POST.get('filtro_pago') == 'mayor': 
                    sql = "SELECT MIN(id) AS id, subtotal AS label, COUNT(*) AS cantidad FROM erp_pago WHERE subtotal > %s  GROUP BY subtotal ORDER BY subtotal;"
                    para = request.POST.get('valor','')
                    data = Pago.objects.raw(sql,[para])
                    mensaje = 'subtotal mayor a: ' + para
                    return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                
                elif request.POST.get('filtro_pago') == 'total':
                    sql = "SELECT MIN(id) AS id, subtotal AS label, COUNT(*) AS cantidad FROM erp_pago GROUP BY subtotal ORDER BY subtotal;"
                    data = Pago.objects.raw(sql)
                    mensaje = 'Por Totales'
                    return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                
                elif request.POST.get('filtro_pago') == 'entre':
                    sql = "SELECT MIN(id) AS id, subtotal AS label, COUNT(*) AS cantidad FROM erp_pago WHERE subtotal BETWEEN %s AND %s GROUP BY subtotal ORDER BY subtotal;"
                    para1 = request.POST.get('valor_minimo','')
                    para2 = request.POST.get('valor_maximo','')
                    data = Pago.objects.raw(sql,[para1,para2])
                    mensaje = 'Entre los subtotales: ' + para1 + ' y ' + para2
                    return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
            
            elif campo == 'fecha_registro':
                if request.POST.get('fecha_inicio') and request.POST.get('fecha_fin'):
                     sql = "SELECT MIN(id) AS id, fecha_registro AS label, COUNT(*) AS cantidad FROM erp_pago WHERE fecha_registro BETWEEN %s AND %s GROUP BY fecha_registro ORDER BY fecha_registro;"
                     para1 = request.POST.get('fecha_inicio','')
                     para2 = request.POST.get('fecha_fin','')
                     data = Pago.objects.raw(sql,[para1,para2])
                     mensaje = 'Entre las fecha: ' + para1 + ' y ' + para2
                     return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                 
            elif campo == 'metodo_pago':
                sql = "SELECT MIN(id) AS id, metodo_pago AS label, COUNT(*) AS cantidad FROM erp_pago GROUP BY metodo_pago ORDER BY metodo_pago;"
                data = Pago.objects.raw(sql)
                mensaje = 'Por Metodos de Pago'
                return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                
        
                

        
        elif tabla == 'erp_categoria':
            tabla = 'categoria'
            campo = request.POST.get('categoriaCampo','')
            if campo == 'estado':
                data = Categoria.objects.raw("SELECT MIN(id) AS id, estado AS label, COUNT(*) AS cantidad FROM erp_categoria GROUP BY estado")
                tipo = request.POST.get('tipo','')
                mensaje = 'estados'
                return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
            
            elif campo == 'fecha_creada':
                if request.POST.get('fecha_inicio') and request.POST.get('fecha_fin'):
                    sql = "SELECT MIN(id) AS id, fecha_creada AS label, COUNT(*) AS cantidad FROM erp_categoria WHERE fecha_creada BETWEEN %s AND %s GROUP BY fecha_creada ORDER BY fecha_creada;"
                    para1 = request.POST.get('fecha_inicio','')
                    para2 = request.POST.get('fecha_fin','')
                    data = Pago.objects.raw(sql,[para1,para2])
                    mensaje = 'Entre las fecha: ' + para1 + ' y ' + para2
                    return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                
        
        elif tabla == 'erp_restaurante':
            tabla = 'restaurante'
            campo = request.POST.get('restauranteCampo','')
            if campo == 'horario_cierre':
                if request.POST.get('filtro_hora') == 'antes':
                        sql = "SELECT MIN(id) AS id, horario_cierre AS label, COUNT(*) AS cantidad FROM erp_restaurante WHERE horario_cierre < %s GROUP BY horario_cierre ORDER BY horario_cierre;"
                        para = request.POST.get('hora_valor','')
                        data = Restaurante.objects.raw(sql,[para])
                        mensaje = 'antes de la hora: ' + para
                        return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                elif request.POST.get('filtro_hora') == 'despues':
                        sql = "SELECT MIN(id) AS id, horario_cierre AS label, COUNT(*) AS cantidad FROM erp_restaurante WHERE horario_cierre > %s GROUP BY horario_cierre ORDER BY horario_cierre;"
                        para = request.POST.get('hora_valor','')
                        data = Restaurante.objects.raw(sql,[para])
                        mensaje = 'despues de la hora: ' + para
                        return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                    
            elif campo == 'horario_apertura':
                if request.POST.get('filtro_hora') == 'antes':
                        sql = "SELECT MIN(id) AS id, horario_apertura AS label, COUNT(*) AS cantidad FROM erp_restaurante WHERE horario_apertura < %s GROUP BY horario_apertura ORDER BY horario_apertura;"
                        para = request.POST.get('hora_valor','')
                        data = Restaurante.objects.raw(sql,[para])
                        mensaje = 'antes de la hora: ' + para
                        return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                elif request.POST.get('filtro_hora') == 'despues':
                        sql = "SELECT MIN(id) AS id, horario_apertura AS label, COUNT(*) AS cantidad FROM erp_restaurante WHERE horario_apertura > %s GROUP BY horario_apertura ORDER BY horario_apertura;"
                        para = request.POST.get('hora_valor','')
                        data = Restaurante.objects.raw(sql,[para])
                        mensaje = 'despues de la hora: ' + para
                        return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
            
            elif campo == 'estado':
                data = Restaurante.objects.raw("SELECT MIN(id) AS id, estado AS label, COUNT(*) AS cantidad FROM erp_restaurante GROUP BY estado")
                tipo = request.POST.get('tipo','')
                mensaje = 'estados'
                return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
            
            elif campo == 'fecha_de_creacion':
                if request.POST.get('filtro_fecha_creacion_inicio') and request.POST.get('filtro_fecha_creacion_fin'):
                    sql = "SELECT MIN(id) AS id, fecha_de_creacion AS label, COUNT(*) AS cantidad FROM erp_restaurante WHERE fecha_de_creacion BETWEEN %s AND %s GROUP BY fecha_de_creacion ORDER BY fecha_de_creacion;"
                    para1 = request.POST.get('filtro_fecha_creacion_inicio','')
                    para2 = request.POST.get('filtro_fecha_creacion_fin','')
                    data = Restaurante.objects.raw(sql,[para1,para2])
                    mensaje = 'Entre las fecha: ' + para1 + ' y ' + para2
                    return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
        
        elif tabla == 'erp_auditoria':
            tabla = 'auditoria'
            campo = request.POST.get('auditoriaCampo','')
            if campo == 'tabla':
                if request.POST.get('tabla_campo') == 'todos':
                    data = Auditoria.objects.raw("SELECT MIN(id) AS id, tabla AS label, COUNT(*) AS cantidad FROM erp_auditoria GROUP BY tabla")
                    tipo = request.POST.get('tipo','')
                    mensaje = 'tablas'
                    return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                else:
                    data = Auditoria.objects.raw("SELECT MIN(id) AS id, tabla AS label, COUNT(*) AS cantidad FROM erp_auditoria WHERE tabla = %s GROUP BY tabla",[request.POST.get('tabla_campo')])
                    tipo = request.POST.get('tipo','')
                    mensaje = 'tablas'
                    return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
            elif campo == 'accion':
                if request.POST.get('accion_campo') == 'todos':
                    data = Auditoria.objects.raw("SELECT MIN(id) AS id, accion AS label, COUNT(*) AS cantidad FROM erp_auditoria GROUP BY accion")
                    tipo = request.POST.get('tipo','')
                    mensaje = 'acciones'
                    return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                else:
                    data = Auditoria.objects.raw("SELECT MIN(id) AS id, accion AS label, COUNT(*) AS cantidad FROM erp_auditoria WHERE accion = %s GROUP BY accion",[request.POST.get('accion_campo')])
                    tipo = request.POST.get('tipo','')
                    mensaje = 'acciones'
                    return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
            
            elif campo == 'fecha_accion':
                if request.POST.get('filtro_fecha_accion') == 'antes':
                     print("Hola456")
                     sql = "SELECT MIN(id) AS id, fecha_accion AS label, COUNT(*) AS cantidad FROM erp_auditoria WHERE fecha_accion < %s GROUP BY fecha_accion ORDER BY fecha_accion;"
                     para = request.POST.get('fecha_valor','')
                     data = Auditoria.objects.raw(sql,[para])
                     mensaje = 'antes de la fecha: ' + para
                     return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                 
                elif request.POST.get('filtro_fecha_accion') == 'despues':
                     sql = "SELECT MIN(id) AS id, fecha_accion AS label, COUNT(*) AS cantidad FROM erp_auditoria WHERE fecha_accion > %s GROUP BY fecha_accion ORDER BY fecha_accion;"
                     para = request.POST.get('fecha_valor','')
                     data = Auditoria.objects.raw(sql,[para])
                     mensaje = 'despues de la fecha: ' + para
                     return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                 
                elif request.POST.get('filtro_fecha_accion') == 'entre':
                     sql = "SELECT MIN(id) AS id, fecha_accion AS label, COUNT(*) AS cantidad FROM erp_auditoria WHERE fecha_accion BETWEEN %s AND %s GROUP BY fecha_accion ORDER BY fecha_accion;"
                     para1 = request.POST.get('filtro_fecha_accion_inicio','')
                     para2 = request.POST.get('filtro_fecha_accion_fin','')
                     data = Auditoria.objects.raw(sql,[para1,para2])
                     mensaje = 'entre de la fecha: ' + para1 + ' y ' + para2
                     return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                    
            
        elif tabla == 'erp_comentarios':
            tabla = 'comentarios'
            campo = request.POST.get('comentariosCampo','')
            if campo == 'respuesta':
                data = Comentarios.objects.raw("SELECT MIN(id) AS id, respuesta AS label, COUNT(*) AS cantidad FROM erp_comentarios GROUP BY respuesta")
                tipo = request.POST.get('tipo','')
                mensaje = 'respuestas'
                return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
            
            elif campo == 'razon':
                if request.POST.get('razon_campo') == 'todas':
                    data = Comentarios.objects.raw("SELECT MIN(id) AS id, razon AS label, COUNT(*) AS cantidad FROM erp_comentarios GROUP BY razon")
                    tipo = request.POST.get('tipo','')
                    mensaje = 'razones'
                    return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                else:
                    data = Comentarios.objects.raw("SELECT MIN(id) AS id, razon AS label, COUNT(*) AS cantidad FROM erp_comentarios WHERE razon = %s GROUP BY razon",[request.POST.get('razon_campo')])
                    tipo = request.POST.get('tipo','')
                    mensaje = 'razones'
                    return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                
            elif campo == "fecha":
                if request.POST.get('filtro_fecha_comentario') == 'antes':
                     sql = "SELECT MIN(id) AS id, fecha AS label, COUNT(*) AS cantidad FROM erp_comentarios WHERE fecha < %s GROUP BY fecha ORDER BY fecha;"
                     para = request.POST.get('fecha_despues_antes','')
                     data = Comentarios.objects.raw(sql,[para])
                     mensaje = 'antes de la fecha: ' + para
                     return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                 
                elif request.POST.get('filtro_fecha_comentario') == 'despues':
                     sql = "SELECT MIN(id) AS id, fecha AS label, COUNT(*) AS cantidad FROM erp_comentarios WHERE fecha > %s GROUP BY fecha ORDER BY fecha;"
                     para = request.POST.get('fecha_despues_antes','')
                     data = Comentarios.objects.raw(sql,[para])
                     mensaje = 'despues de la fecha: ' + para
                     return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                 
                else:
                     sql = "SELECT MIN(id) AS id, fecha AS label, COUNT(*) AS cantidad FROM erp_comentarios WHERE fecha BETWEEN %s AND %s GROUP BY fecha ORDER BY fecha;"
                     para1 = request.POST.get('fecha_inicio','')
                     para2 = request.POST.get('fecha_fin','')
                     data = Comentarios.objects.raw(sql,[para1,para2])
                     mensaje = 'entre de la fecha: ' + para1 + ' y ' + para2
                     return render(request, 'ESTADISTICAS/index.html', {'tabla':tabla, 'data':data, 'tipo':tipo, 'campo':campo, 'mensaje':mensaje})
                
                    
    
    categorias = Categoria.objects.all()
    return render(request, 'ESTADISTICAS/index.html', {'categoria':categorias})