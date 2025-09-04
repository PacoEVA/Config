document.addEventListener("DOMContentLoaded", function () {
  const tabla = document.getElementById("tablaSelect");
  if (tabla) {
    const hpDiv = document.getElementById("hp");

    // Generar automáticamente los campos para la tabla seleccionada por defecto
    const eleccionInicial = tabla.options[tabla.selectedIndex].value;
    generarCamposTabla(eleccionInicial);

    // Escuchar cambios en el select de tablas
    tabla.addEventListener("change", function () {
      const eleccion = tabla.options[tabla.selectedIndex].value;
      generarCamposTabla(eleccion);
    });

    function generarCamposTabla(eleccion) {
      if (hpDiv) {
        switch (eleccion) {
          case "erp_pedido":
            hpDiv.innerHTML = `
              <label for="pedidosSelect">Campos del modelo Pedidos:</label>
              <select class="form-control" id="pedidosSelect" name="SELcampo">
                  <option value="cliente">Clientes</option>
                  <option value="restaurante">Restaurantes</option>
                  <option value="fecha_pedido">Fecha de Pedido</option>
                  <option value="estado">Estado</option>
                  <option value="total">Total</option>
                  <option value="metodo_pago">Método de Pago</option>
              </select>
              <div id="filtros"></div>
            `;

            const pedidosSelect = document.getElementById("pedidosSelect");
            const filtrosDivped = document.getElementById("filtros");

            generarFiltrosPedidos(pedidosSelect.value);

            pedidosSelect.addEventListener("change", function () {
              generarFiltrosPedidos(pedidosSelect.value);
            });

            function generarFiltrosPedidos(campoSeleccionado) {
              if (campoSeleccionado === "fecha_pedido") {
                filtrosDivped.innerHTML = `
                  <label for="fechaFiltro">Filtros para FECHA DE PEDIDO:</label>
                  <select class="form-control" id="fechaFiltro" name="filtro_fecha_pedido" required>
                      <option value="antes">Antes de</option>
                      <option value="despues">Después de</option>
                      <option value="entre">Entre</option>
                  </select>
                  <div id="fechaInput"></div>
                `;

                const fechaFiltro = document.getElementById("fechaFiltro");
                const fechaInputDiv = document.getElementById("fechaInput");

                generarCamposFecha(fechaFiltro.value);

                fechaFiltro.addEventListener("change", function () {
                  generarCamposFecha(fechaFiltro.value);
                });

                function generarCamposFecha(filtroSeleccionado) {
                  if (filtroSeleccionado === "antes" || filtroSeleccionado === "despues") {
                    fechaInputDiv.innerHTML = `
                      <label for="fechaValor">Seleccione una fecha:</label>
                      <input type="date" class="form-control" id="fechaValor" name="fecha_valor" required>
                    `;
                  } else if (filtroSeleccionado === "entre") {
                    fechaInputDiv.innerHTML = `
                      <label for="fechaInicio">Fecha inicio:</label>
                      <input type="date" class="form-control mb-2" id="fechaInicio" name="filtro_fecha_pedido_inicio" required>
                      <label for="fechaFin">Fecha fin:</label>
                      <input type="date" class="form-control" id="fechaFin" name="filtro_fecha_pedido_fin" required>
                    `;
                  } else {
                    fechaInputDiv.innerHTML = "";
                  }
                }
              } else if (campoSeleccionado === "total") {
                filtrosDivped.innerHTML = `
                  <label for="totalFiltro">Filtros para TOTAL:</label>
                  <select class="form-control" id="totalFiltro" name="filtro_total" required>
                      <option value="mayor">Mayor que</option>
                      <option value="menor">Menor que</option>
                      <option value="igual">Igual a</option>
                      <option value="entre">Entre</option>
                  </select>
                  <div id="totalInput"></div>
                `;

                const totalFiltro = document.getElementById("totalFiltro");
                const totalInputDiv = document.getElementById("totalInput");

                generarCamposTotal(totalFiltro.value);

                totalFiltro.addEventListener("change", function () {
                  generarCamposTotal(totalFiltro.value);
                });

                function generarCamposTotal(filtroSeleccionado) {
                  if (filtroSeleccionado === "entre") {
                    totalInputDiv.innerHTML = `
                      <label for="totalValor1">Ingrese un valor mínimo:</label>
                      <input type="number" class="form-control" id="totalValor1" name="filtro_total_min" required>
                      <label for="totalValor2">Ingrese un valor máximo:</label>
                      <input type="number" class="form-control" id="totalValor2" name="filtro_total_max" required>
                    `;
                  } else {
                    totalInputDiv.innerHTML = `
                      <label for="totalValor">Ingrese un valor:</label>
                      <input type="number" class="form-control" id="totalValor" name="filtro_valor" required>
                    `;
                  }
                }
              } else {
                filtrosDivped.innerHTML = "";
              }
            }
            break;

              case "erp_usuario":
                // Inyectar el select de campos de Usuario y el contenedor de filtros
                hpDiv.innerHTML = `
                  <label for="usuarioSelect">Campos del modelo Usuario:</label>
                  <select class="form-control" id="usuarioSelect" name="usuarioCampo">
                    <option value="fecha_de_ingreso">Fecha de Ingreso</option>
                    <option value="ciudad">Ciudad</option>
                    <option value="casa_apto">Casa/Apartamento</option>
                    <option value="verificacion">Verificación</option>
                  </select>
                  <div id="filtros"></div>
                `;
              
                // Referencias al nuevo select y al div de filtros
                const usuarioSelect = document.getElementById("usuarioSelect");
                const filtrosDivusu = document.getElementById("filtros");
              
                // Generar filtros automáticamente al cargar el valor predeterminado
                generarFiltrosUsuario(usuarioSelect.value);
              
                usuarioSelect.addEventListener("change", function () {
                  generarFiltrosUsuario(usuarioSelect.value);
                });
              
                function generarFiltrosUsuario(campoSeleccionado) {
                  filtrosDivusu.innerHTML = ""; // Limpiar antes de generar nuevos filtros
              
                  if (campoSeleccionado === "fecha_de_ingreso") {
                    // Rango de fechas
                    filtrosDivusu.innerHTML = `
                      <label for="fechaInicio">Fecha inicio:</label>
                      <input type="date" class="form-control" id="fechaInicio" name="fecha_inicio" required>
                      <label for="fechaFin" class="mt-2">Fecha fin:</label>
                      <input type="date" class="form-control" id="fechaFin" name="fecha_fin" required>
                    `;
                  } else if (campoSeleccionado === "ciudad") {
                    // Select de municipios
                    filtrosDivusu.innerHTML = `
                      <label for="ciudadFiltro">Ciudad:</label>
                      <select class="form-control" id="ciudadFiltro" name="ciudad" required>
                        <option value="sd">Santo Domingo</option>
                        <option value="stgo">Santiago</option>
                        <option value="la">La Vega</option>
                        <option value="spm">San Pedro de Macorís</option>
                        <option value="hn">Higüey</option>
                        <option value="sc">San Cristóbal</option>
                        <option value="mj">Moca</option>
                        <option value="bn">Bonao</option>
                        <option value="pp">Puerto Plata</option>
                        <option value="lb">La Romana</option>
                        <option value="mr">Montecristi</option>
                        <option value="az">Azua</option>
                        <option value="bd">Barahona</option>
                        <option value="sm">San Francisco de Macorís</option>
                        <option value="nj">Nagua</option>
                        <option value="cm">Cotuí</option>
                        <option value="bl">Bayaguana</option>
                        <option value="bc">Boca Chica</option>
                        <option value="jf">Jarabacoa</option>
                        <option value="cn">Constanza</option>
                      </select>
                    `;
                  } else {
                    filtrosDivusu.innerHTML = ""; // Limpiar si no hay filtros aplicables
                  }
                }
                break;
            

                case "erp_restaurante":
                  // Inyectar el select de campos de Restaurante y el contenedor de filtros
                  hpDiv.innerHTML = `
                    <label for="restauranteSelect">Campos del modelo Restaurante:</label>
                    <select class="form-control" id="restauranteSelect" name="restauranteCampo" required>
                        <option value="horario_apertura">Horario de Apertura</option>
                        <option value="horario_cierre">Horario de Cierre</option>
                        <option value="estado">Estado</option>
                        <option value="fecha_de_creacion">Fecha de Creación</option>
                    </select>
                    <div id="filtros"></div>
                  `;
                
                  // Obtener referencias al nuevo select y al div de filtros
                  const restauranteSelect = document.getElementById("restauranteSelect");
                  const filtrosDivres = document.getElementById("filtros");
                
                  // Generar filtros automáticamente al cargar el valor predeterminado
                  generarFiltrosRestaurante(restauranteSelect.value);
                
                  restauranteSelect.addEventListener("change", function () {
                    generarFiltrosRestaurante(restauranteSelect.value);
                  });
                
                  function generarFiltrosRestaurante(campoSeleccionado) {
                    filtrosDivres.innerHTML = ""; // Limpiar antes de generar nuevos filtros
                
                    if (campoSeleccionado === "fecha_de_creacion") {
                      // Filtros para fecha de creación
                      filtrosDivres.innerHTML = `
                        <label for="fechaInicio">Fecha inicio:</label>
                        <input type="date" class="form-control" id="fechaInicio" name="filtro_fecha_creacion_inicio" required>
                        <label for="fechaFin" class="mt-2">Fecha fin:</label>
                        <input type="date" class="form-control" id="fechaFin" name="filtro_fecha_creacion_fin" required>
                      `;
                    } else if (campoSeleccionado === "horario_apertura" || campoSeleccionado === "horario_cierre") {
                      // Filtros para horario
                      filtrosDivres.innerHTML = `
                        <label for="horaFiltro">Filtrar por hora:</label>
                        <select class="form-control" id="horaFiltro" name="filtro_hora" required>
                            <option value="antes">Antes de</option>
                            <option value="despues">Después de</option>
                        </select>
                        <input type="time" class="form-control mt-2" id="horaValor" name="hora_valor" required>
                      `;
                    } else {
                      filtrosDivres.innerHTML = ""; // Limpiar si no hay filtros aplicables
                    }
                  }
                  break;

                case "erp_categoria":
                  // Inyectar el select de campos de Categoría y el contenedor de filtros
                  hpDiv.innerHTML = `
                    <label for="categoriaSelect">Campos del modelo Categoría:</label>
                    <select class="form-control" id="categoriaSelect" name="categoriaCampo" required>
                        <option value="estado">Estado</option>
                        <option value="fecha_creada">Fecha Creada</option>
                    </select>
                    <div id="filtros"></div>
                  `;

                  // Obtener referencias al nuevo select y al div de filtros
                  const categoriaSelect = document.getElementById("categoriaSelect");
                  const filtrosDivcat = document.getElementById("filtros");

                  // Generar filtros automáticamente al cargar el valor predeterminado
                  generarFiltrosCategoria(categoriaSelect.value);

                  categoriaSelect.addEventListener("change", function () {
                    generarFiltrosCategoria(categoriaSelect.value);
                  });

                  function generarFiltrosCategoria(campoSeleccionado) {
                    filtrosDivcat.innerHTML = ""; // Limpiar antes de generar nuevos filtros

                    if (campoSeleccionado === "fecha_creada") {
                      // Rango de fechas
                      filtrosDivcat.innerHTML = `
                        <label for="fechaInicio">Fecha inicio:</label>
                        <input type="date" class="form-control" id="fechaInicio" name="fecha_inicio" required>
                        <label for="fechaFin" class="mt-2">Fecha fin:</label>
                        <input type="date" class="form-control" id="fechaFin" name="fecha_fin" required>
                      `;
                    } else {
                      filtrosDivcat.innerHTML = ""; // Limpiar si no hay filtros aplicables
                    }
                  }
                  break;

                  case "erp_auditoria":
                    // Inyectar el select de campos de Auditoría y el contenedor de filtros
                    hpDiv.innerHTML = `
                      <label for="auditoriaSelect">Campos del modelo Auditoría:</label>
                      <select class="form-control" id="auditoriaSelect" name="auditoriaCampo" required>
                          <option value="tabla">Tabla</option>
                          <option value="accion">Acción</option>
                          <option value="fecha_accion">Fecha de Acción</option>
                      </select>
                      <div id="filtros"></div>
                    `;
                  
                    // Obtener referencias al nuevo select y al div de filtros
                    const auditoriaSelect = document.getElementById("auditoriaSelect");
                    const filtrosDivaud = document.getElementById("filtros");
                  
                    // Generar filtros automáticamente al cargar el valor predeterminado
                    generarFiltrosAuditoria(auditoriaSelect.value);
                  
                    auditoriaSelect.addEventListener("change", function () {
                      generarFiltrosAuditoria(auditoriaSelect.value);
                    });
                  
                    function generarFiltrosAuditoria(campoSeleccionado) {
                      filtrosDivaud.innerHTML = ""; // Limpiar antes de generar nuevos filtros
                  
                      if (campoSeleccionado === "fecha_accion") {
                        // Filtros para fecha de acción
                        filtrosDivaud.innerHTML = `
                          <label for="fechaFiltro">Filtros para FECHA DE ACCIÓN:</label>
                          <select class="form-control" id="fechaFiltro" name="filtro_fecha_accion" required>
                              <option value="antes">Antes de</option>
                              <option value="despues">Después de</option>
                              <option value="entre">Entre</option>
                          </select>
                          <div id="fechaInput"></div>
                        `;
                  
                        const fechaFiltro = document.getElementById("fechaFiltro");
                        const fechaInputDiv = document.getElementById("fechaInput");
                  
                        generarCamposFecha(fechaFiltro.value);
                  
                        fechaFiltro.addEventListener("change", function () {
                          generarCamposFecha(fechaFiltro.value);
                        });
                  
                        function generarCamposFecha(filtroSeleccionado) {
                          if (filtroSeleccionado === "antes" || filtroSeleccionado === "despues") {
                            fechaInputDiv.innerHTML = `
                              <label for="fechaValor">Seleccione una fecha:</label>
                              <input type="date" class="form-control" id="fechaValor" name="fecha_valor" required>
                            `;
                          } else if (filtroSeleccionado === "entre") {
                            fechaInputDiv.innerHTML = `
                              <label for="fechaInicio">Fecha inicio:</label>
                              <input type="date" class="form-control mb-2" id="fechaInicio" name="filtro_fecha_accion_inicio" required>
                              <label for="fechaFin">Fecha fin:</label>
                              <input type="date" class="form-control" id="fechaFin" name="filtro_fecha_accion_fin" required>
                            `;
                          } else {
                            fechaInputDiv.innerHTML = "";
                          }
                        }
                      } else if (campoSeleccionado === "tabla") {
                        // Filtros para tabla
                        filtrosDivaud.innerHTML = `
                          <label for="tablaFiltro">Tablas disponibles:</label>
                          <select class="form-control" id="tablaFiltro" name="tabla_campo" required>
                              <option value="todos">Todos</option>
                              <option value="Usuario">Usuario</option>
                              <option value="Comentarios">Comentarios</option>
                              <option value="Categoria">Categoría</option>
                              <option value="Restaurante">Restaurante</option>
                              <option value="Auditoria">Auditoría</option>
                              <option value="Producto">Producto</option>
                              <option value="Pedido">Pedido</option>
                              <option value="Pago">Pago</option>
                          </select>
                        `;
                      } else if (campoSeleccionado === "accion") {
                        // Filtros para acción
                        filtrosDivaud.innerHTML = `
                          <label for="accionFiltro">Acciones disponibles:</label>
                          <select class="form-control" id="accionFiltro" name="accion_campo" required>
                              <option value="todos">Todos</option>
                              <option value="CREATE">Create</option>
                              <option value="UPDATE">Update</option>
                              <option value="DELETE">Delete</option>
                              <option value="INSERT">Insert</option>
                          </select>
                        `;
                      } else {
                        filtrosDivaud.innerHTML = ""; // Limpiar si no hay filtros aplicables
                      }
                    }
                    break;

                  case "erp_comentarios":
                    // Inyectar el select de campos de Comentarios y el contenedor de filtros
                    hpDiv.innerHTML = `
                      <label for="comentariosSelect">Campos del modelo Comentarios:</label>
                      <select class="form-control" id="comentariosSelect" name="comentariosCampo" required>
                          <option value="razon">Razón</option>
                          <option value="fecha">Fecha</option>
                          <option value="respuesta">Respuesta</option>
                      </select>
                      <div id="filtros"></div>
                    `;
                  
                    // Obtener referencias al nuevo select y al div de filtros
                    const comentariosSelect = document.getElementById("comentariosSelect");
                    const filtrosDivcom = document.getElementById("filtros");
                  
                    // Generar filtros automáticamente al cargar el valor predeterminado
                    generarFiltrosComentarios(comentariosSelect.value);
                  
                    comentariosSelect.addEventListener("change", function () {
                      generarFiltrosComentarios(comentariosSelect.value);
                    });
                  
                    function generarFiltrosComentarios(campoSeleccionado) {
                      filtrosDivcom.innerHTML = ""; // Limpiar antes de generar nuevos filtros
                  
                      if (campoSeleccionado === "fecha") {
                        // Filtros para fecha
                        filtrosDivcom.innerHTML = `
                          <label for="fechaFiltro">Filtros para FECHA:</label>
                          <select class="form-control" id="fechaFiltro" name="filtro_fecha_comentario" required>
                              <option value="antes">Antes de</option>
                              <option value="despues">Después de</option>
                              <option value="entre">Entre</option>
                          </select>
                          <div id="fechaInput"></div>
                        `;
                  
                        const fechaFiltro = document.getElementById("fechaFiltro");
                        const fechaInputDiv = document.getElementById("fechaInput");
                  
                        // Generar campos automáticamente para el valor predeterminado
                        generarCamposFecha(fechaFiltro.value);
                  
                        fechaFiltro.addEventListener("change", function () {
                          generarCamposFecha(fechaFiltro.value);
                        });
                  
                        function generarCamposFecha(filtroSeleccionado) {
                          if (filtroSeleccionado === "antes" || filtroSeleccionado === "despues") {
                            fechaInputDiv.innerHTML = `
                              <label for="fechaValor">Seleccione una fecha:</label>
                              <input type="date" class="form-control" id="fechaValor" name="fecha_despues_antes" required>
                            `;
                          } else if (filtroSeleccionado === "entre") {
                            fechaInputDiv.innerHTML = `
                              <label for="fechaInicio">Fecha inicio:</label>
                              <input type="date" class="form-control mb-2" id="fechaInicio" name="fecha_inicio" required>
                              <label for="fechaFin">Fecha fin:</label>
                              <input type="date" class="form-control" id="fechaFin" name="fecha_fin" required>
                            `;
                          } else {
                            fechaInputDiv.innerHTML = "";
                          }
                        }
                      } else if (campoSeleccionado === "razon") {
                        // Filtros para razón
                        filtrosDivcom.innerHTML = `
                          <label for="razonFiltro">Razones disponibles:</label>
                          <select class="form-control" id="razonFiltro" name="razon_campo" required>
                              <option value="todas">Todas</option>
                              <option value="pedido">Pedido</option>
                              <option value="mejora">Mejora</option>
                              <option value="restaurante">Restaurante</option>
                              <option value="tecnico">Técnico</option>
                              <option value="producto">Producto</option>
                          </select>
                        `;
                      } else {
                        filtrosDivcom.innerHTML = ""; // Limpiar si no hay filtros aplicables
                      }
                    }
                    break;

              case "erp_pago":
                // Inyectar el select de campos de Pago y el contenedor de filtros
                hpDiv.innerHTML = `
                  <label for="pagoSelect">Campos del modelo Pago:</label>
                  <select class="form-control" id="pagoSelect" name="pagoCampo" required>
                      <option value="itbis">ITBIS</option>
                      <option value="subtotal">Subtotal</option>
                      <option value="total">Total</option>
                      <option value="fecha_registro">Fecha de Registro</option>
                      <option value="metodo_pago">Método de Pago</option>
                  </select>
                  <div id="filtros"></div>
                `;
              
                const pagoSelect = document.getElementById("pagoSelect");
                const filtrosDivpag = document.getElementById("filtros");
              
                // Generar filtros automáticamente al cargar el valor predeterminado
                generarFiltrosPago(pagoSelect.value);
              
                pagoSelect.addEventListener("change", function () {
                  generarFiltrosPago(pagoSelect.value);
                });
              
                function generarFiltrosPago(campoSeleccionado) {
                  filtrosDivpag.innerHTML = ""; // Limpiar antes de generar nuevos filtros
              
                  if (["itbis", "subtotal", "total"].includes(campoSeleccionado)) {
                    // Filtros para campos numéricos
                    filtrosDivpag.innerHTML = `
                      <label for="pagoFiltro">Filtros para ${campoSeleccionado.toUpperCase()}:</label>
                      <select class="form-control" id="pagoFiltro" name="filtro_pago" required>
                          <option value="mayor">Mayor que</option>
                          <option value="menor">Menor que</option>
                          <option value="igual">Igual a</option>
                          <option value="entre">Entre</option>
                      </select>
                      <div id="pagoInput"></div>
                    `;
              
                    const pagoFiltro = document.getElementById("pagoFiltro");
                    const pagoInputDiv = document.getElementById("pagoInput");
              
                    // Generar campos automáticamente para el valor predeterminado
                    generarCamposPago(pagoFiltro.value);
              
                    pagoFiltro.addEventListener("change", function () {
                      generarCamposPago(pagoFiltro.value);
                    });
              
                    function generarCamposPago(filtroSeleccionado) {
                      if (filtroSeleccionado === "mayor" || filtroSeleccionado === "menor" || filtroSeleccionado === "igual") {
                        pagoInputDiv.innerHTML = `
                          <label for="pagoValor">Ingrese un valor:</label>
                          <input type="number" class="form-control" id="pagoValor" placeholder="Ingrese un valor" name="valor" required>
                        `;
                      } else if (filtroSeleccionado === "entre") {
                        pagoInputDiv.innerHTML = `
                          <label for="pagoValor1">Ingrese un valor mínimo:</label>
                          <input type="number" class="form-control mb-2" id="pagoValor1" name="valor_minimo" required>
                          <label for="pagoValor2">Ingrese un valor máximo:</label>
                          <input type="number" class="form-control" id="pagoValor2" name="valor_maximo" required>
                        `;
                      } else {
                        pagoInputDiv.innerHTML = "";
                      }
                    }
                  } else if (campoSeleccionado === "fecha_registro") {
                    // Filtros para fecha de registro
                    filtrosDivpag.innerHTML = `
                      <label for="fechaInicio">Fecha inicio:</label>
                      <input type="date" class="form-control" id="fechaInicio" name="fecha_inicio" required>
                      <label for="fechaFin" class="mt-2">Fecha fin:</label>
                      <input type="date" class="form-control" id="fechaFin" name="fecha_fin" required>
                    `;
                  }  else {
                    filtrosDivpag.innerHTML = ""; // Limpiar si no hay filtros aplicables
                  }
                }
                break;

                case "erp_producto":
                  hpDiv.innerHTML = `
                    <label for="productoSelect">Campos del modelo Producto:</label>
                    <select class="form-control" id="productoSelect" name="SELcampo">
                        <option value="precio">Precio</option>
                        <option value="categoria">Categoría</option>
                        <option value="stock">Stock</option>
                        <option value="fecha_creacion">Fecha de Creación</option>
                    </select>
                    <div id="filtros"></div>
                  `;

                  const productoSelect = document.getElementById("productoSelect");
                  const filtrosDivpro = document.getElementById("filtros");

                  generarFiltrosProducto(productoSelect.value);

                  productoSelect.addEventListener("change", function () {
                    generarFiltrosProducto(productoSelect.value);
                  });

                  function generarFiltrosProducto(campoSeleccionado) {
                    if (["precio", "stock"].includes(campoSeleccionado)) {
                      filtrosDivpro.innerHTML = `
                        <label for="productoFiltro">Filtros para ${campoSeleccionado.toUpperCase()}:</label>
                        <select class="form-control" id="productoFiltro" name="filtro_precio_stock" required>
                            <option value="mayor">Mayor que</option>
                            <option value="menor">Menor que</option>
                            <option value="igual">Igual a</option>
                            <option value="entre">Entre</option>
                        </select>
                        <div id="productoInput"></div>
                      `;

                      const productoFiltro = document.getElementById("productoFiltro");
                      const productoInputDiv = document.getElementById("productoInput");

                      generarCamposProducto(productoFiltro.value);

                      productoFiltro.addEventListener("change", function () {
                        generarCamposProducto(productoFiltro.value);
                      });

                      function generarCamposProducto(filtroSeleccionado) {
                        if (filtroSeleccionado === "mayor" || filtroSeleccionado === "menor" || filtroSeleccionado === "igual") {
                          productoInputDiv.innerHTML = `
                            <label for="productoValor">Ingrese un valor:</label>
                            <input type="number" class="form-control" id="productoValor" name="filtro_precio" required>
                          `;
                        } else if (filtroSeleccionado === "entre") {
                          productoInputDiv.innerHTML = `
                            <label for="productoValor1">Ingrese un valor mínimo:</label>
                            <input type="number" class="form-control mb-2" id="productoValor1" name="filtro_precio_min" required>
                            <label for="productoValor2">Ingrese un valor máximo:</label>
                            <input type="number" class="form-control" id="productoValor2" name="filtro_precio_max" required>
                          `;
                        } else {
                          productoInputDiv.innerHTML = "";
                        }
                      }
                    } else if (campoSeleccionado === "fecha_creacion") {
                      filtrosDivpro.innerHTML = `
                        <label for="fechaInicio">Fecha inicio:</label>
                        <input type="date" class="form-control" id="fechaInicio" name="filtro_fecha_creacion_inicio" required>
                        <label for="fechaFin" class="mt-2">Fecha fin:</label>
                        <input type="date" class="form-control" id="fechaFin" name="filtro_fecha_creacion_fin" required>
                      `;
                    } else if (campoSeleccionado === "categoria") {
                      filtrosDivpro.innerHTML = `
                        <label for="categoriaFiltro">Categoría:</label>
                        <select class="form-control" id="categoriaFiltro" name="filtro_categoria" required>
                            <option value="electronica">Electrónica</option>
                            <option value="ropa">Ropa</option>
                            <option value="hogar">Hogar</option>
                            <option value="alimentos">Alimentos</option>
                            <option value="otros">Otros</option>
                        </select>
                      `;
                    } else {
                      filtrosDivpro.innerHTML = "";
                    }
                  }
                  break;

                default:
                  console.warn("Opción no reconocida:", eleccion);
                  hpDiv.innerHTML = "";
                  break;
              }
            } else {
              console.warn("El elemento con id 'hp' no fue encontrado.");
            }
          }
        } else {
          console.warn("El elemento con id 'tablaSelect' no fue encontrado.");
        }
      });