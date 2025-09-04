try {
    const tarjeta = document.getElementById('metodo_pago')
    const ver_tarjeta = document.getElementById('ver_tarjeta')
    const pago = document.getElementById('pago')

    tarjeta.addEventListener('change', (e) =>{
        if(e.target.value === "tarjeta"){
        ver_tarjeta.style.display = 'block'
        pago.textContent = '💳'
        }
        else{
        ver_tarjeta.style.display = 'none'
        pago.textContent = '💵'
        }
    })
    
} catch (error) {
    
}
    


function agregarAlCarrito(id, nombre, precio, imagen) {
    let carrito = JSON.parse(localStorage.getItem("carrito")) || [];
   

    // Buscar si el producto ya está en el carrito
    let productoExistente = carrito.find(item => item.id === id);

    if (productoExistente) {
        productoExistente.cantidad += 1; 
        // Aumenta la cantidad si ya está en el carrito
    } else {
        
        
        carrito.push({
            id: id,
            nombre: nombre,
            precio: parseFloat(precio),
            imagen: imagen,
            cantidad: 1
        });
        alert("Producto agregado al carrito");
    }

    // Guardar el carrito actualizado en LocalStorage
    localStorage.setItem("carrito", JSON.stringify(carrito));

    // Actualizar el contador en la barra de navegación
    actualizarContadorCarrito();
}

function actualizarContadorCarrito() {
    let carrito = JSON.parse(localStorage.getItem("carrito")) || [];
    document.getElementById("carrito-counter").textContent = carrito.length;
}

// Cargar el contador al iniciar la pagina
document.addEventListener("DOMContentLoaded", actualizarContadorCarrito);

// Mostrar los productos en la página de carrito y demas funciones

function cargarCarrito() {
    
    let carrito = JSON.parse(localStorage.getItem("carrito")) || [];
    let tbody = document.getElementById("carrito-body");
    let subtotalCarrito = 0;
    let itbisCarrito = 0;
    let totalCarrito = 0;
    
    tbody.innerHTML = ""; // Limpiar tabla antes de actualizar

    carrito.forEach((item, index) => {
        let subtotal = item.precio * item.cantidad;
        let itbis = (item.precio * item.cantidad) * 0.18;
        let total = itbis + subtotal;
        subtotalCarrito += subtotal;
        itbisCarrito += itbis;
        totalCarrito += total;

        tbody.innerHTML += `
            <tr>
                <td><img src="${item.imagen}" width="50"></td>
                <td>${item.nombre}</td>
                <td>$${item.precio}</td>
                <td>
                    <button id = 'menos' class = 'Cambiar_cantidad' onclick="cambiarCantidad(${index}, -1)">-</button>
                    ${item.cantidad}
                    <button id = 'mas' class = 'Cambiar_cantidad' onclick="cambiarCantidad(${index}, 1)">+</button>

                </td>
                <td><button id = 'eliminar' onclick="eliminarProducto(${index})">❌</button></td>
            </tr>
        `;
    });

    document.getElementById("subtotal-carrito").textContent = subtotalCarrito.toFixed(2);
    document.getElementById("itbis-carrito").textContent = itbisCarrito.toFixed(2);
    document.getElementById("total-carrito").textContent = totalCarrito.toFixed(2);

}

// Modificar la cantidad de productos
function cambiarCantidad(index, cambio) {
    let carrito = JSON.parse(localStorage.getItem("carrito")) || [];

    if (carrito[index].cantidad + cambio > 0) {
        carrito[index].cantidad += cambio;
    } else {
        carrito.splice(index, 1);
    }

    localStorage.setItem("carrito", JSON.stringify(carrito));
    cargarCarrito();
    actualizarContadorCarrito();
}

// Eliminar un producto del carrito
function eliminarProducto(index) {
    let carrito = JSON.parse(localStorage.getItem("carrito")) || [];
    carrito.splice(index, 1);
    
    localStorage.setItem("carrito", JSON.stringify(carrito));
    cargarCarrito();
    actualizarContadorCarrito();
}

// Vaciar todo el carrito
function vaciarCarrito() {
    localStorage.removeItem("carrito");
    cargarCarrito();
    actualizarContadorCarrito();
}

// Simular la compra
function realizarCompra() {
    let opciones = []
    let carrito = JSON.parse(localStorage.getItem("carrito")) || []
    if (carrito.length === 0) {
        alert("El carrito está vacío.")
        return;
    }

    // Obtenemos los totales del carrito
    let subtotal = carrito.reduce((sum, item) => sum + item.precio * item.cantidad, 0)
    let itbis = carrito.reduce((sum, item) => sum + (item.precio * item.cantidad) * 0.18, 0)
    let total = subtotal + itbis

    // Obtenemos los valores de los campos adicionales
    let direccion = document.getElementById("tipo_direccion").value
    
    if (direccion === "guardada") {
        opciones.unshift("guardada")
    } else {
        let direccion = document.getElementById("direccion").value
        let lat = document.getElementById("id_lat").value
        let log = document.getElementById("id_log").value

        if (!direccion) {
        alert("La dirección de envío es obligatoria.");
        return;
        }

        if (!lat) {
        alert("La latitud es obligatoria.");
        return;
        }

        if (!log) {
        alert("La longitud es obligatoria.");
        return;
        }
        opciones.unshift(direccion,lat,log)
    }
    let detalles = document.getElementById("detalles").value;
    let metodo_pago = document.getElementById("metodo_pago").value


    if (!metodo_pago) {
        alert("El método de pago es obligatorio.");
        return;
    }

   console.log(opciones)
    
    // Enviar los datos al servidor
    fetch("/realizarpedido/", {
        method: "POST",
        credentials: "same-origin",
        headers: {
            "Content-Type": "application/json",
            "X-CSRFToken": getCSRFToken()
        },
        body: JSON.stringify({
            productos: carrito.map(item => ({
                id: item.id,
                nombre: item.nombre,
                precio: item.precio,
                cantidad: item.cantidad
            })),
            total: total,
            opciones: opciones,
            detalles: detalles,
            metodo_pago: metodo_pago,
            itbis: itbis,
            subtotal: subtotal
        })
    })
    .then(response => {
        if (!response.ok) {
            throw new Error('Error en la respuesta del servidor: ' + response.status);
        }
        return response.json();
    })
    .then(data => {
        if (data.mensaje) {
            alert("✅" + data.mensaje);
            vaciarCarrito();
        } else if (data.info) {
            alert("❕ Informacion: " + data.info);
        }
        else {
            alert("❌ Error: " + data.error);
        }
    })
    .catch(error => console.log('error'));
}

// Función para obtener el token CSRF si lo necesitas
function getCSRFToken() {
    const cookieValue = document.cookie.split('; ')
        .find(row => row.startsWith('csrftoken='))
        ?.split('=')[1];
    if (!cookieValue) {
        console.error("CSRF token not found");
    }
    return cookieValue;
}

function prueba(id){
    let carrito = JSON.parse(localStorage.getItem("carrito")) || [];
    const btncarrito = document.getElementById('btncarrito-'+ id)

    if(carrito.find(item => item.id === id)){
        btncarrito.textContent = '🛒✅'
    }
    else{
        btncarrito.textContent = '🛒✅'
    }
        
}

// Cargar el carrito al abrir la página
document.addEventListener("DOMContentLoaded", cargarCarrito())