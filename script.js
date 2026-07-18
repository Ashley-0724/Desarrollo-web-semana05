// =======================
// OBTENER ELEMENTOS DEL FORMULARIO
// =======================

const formulario = document.getElementById("formRegistro");
const nombre = document.getElementById("nombreRegistro");
const descripcion = document.getElementById("descripcion");
const tipo = document.getElementById("tipo");
const mensaje = document.getElementById("mensajeRegistro");
const spinner = document.getElementById("spinnerCarga");
const lista = document.getElementById("lista");
const contador = document.getElementById("contador");

const errorNombre = document.getElementById("errorNombre");
const errorDescripcion = document.getElementById("errorDescripcion");
const errorTipo = document.getElementById("errorTipo");

// =======================
// ARREGLO DE SOLICITUDES
// (Preparado para Flask)
// =======================

let solicitudes = [];

// =======================
// VALIDACIONES
// =======================

function validarNombre() {

    if (nombre.value.trim().length < 3) {

        nombre.classList.add("is-invalid");
        nombre.classList.remove("is-valid");

        errorNombre.textContent =
            "El nombre debe tener mínimo 3 caracteres.";

        return false;
    }

    nombre.classList.remove("is-invalid");
    nombre.classList.add("is-valid");

    errorNombre.textContent = "";

    return true;
}

function validarDescripcion() {

    if (descripcion.value.trim().length < 10) {

        descripcion.classList.add("is-invalid");
        descripcion.classList.remove("is-valid");

        errorDescripcion.textContent =
            "La descripción debe tener mínimo 10 caracteres.";

        return false;
    }

    descripcion.classList.remove("is-invalid");
    descripcion.classList.add("is-valid");

    errorDescripcion.textContent = "";

    return true;
}

function validarTipo() {

    if (tipo.value === "") {

        tipo.classList.add("is-invalid");
        tipo.classList.remove("is-valid");

        errorTipo.textContent =
            "Seleccione un tipo.";

        return false;
    }

    tipo.classList.remove("is-invalid");
    tipo.classList.add("is-valid");

    errorTipo.textContent = "";

    return true;
}

// =======================
// VALIDACIONES EN TIEMPO REAL
// =======================

nombre.addEventListener("input", validarNombre);
nombre.addEventListener("blur", validarNombre);

descripcion.addEventListener("input", validarDescripcion);
descripcion.addEventListener("blur", validarDescripcion);

tipo.addEventListener("change", validarTipo);
tipo.addEventListener("blur", validarTipo);

// =======================
// RENDERIZAR SOLICITUDES
// =======================

function renderizarSolicitudes() {

    lista.innerHTML = "";

    // Condición solicitada
    if (solicitudes.length === 0) {

        lista.innerHTML = `
            <div class="alert alert-warning">
                No existen solicitudes registradas.
            </div>
        `;

        contador.textContent = 0;

        return;
    }

    // Estructura repetitiva
    solicitudes.forEach((solicitud, indice) => {

        lista.innerHTML += `
            <div class="card mt-3 shadow">

                <div class="card-body">

                    <h5 class="card-title">
                        ${solicitud.nombre}
                    </h5>

                    <p>
                        <strong>Descripción:</strong>
                        ${solicitud.descripcion}
                    </p>

                    <p>
                        <strong>Tipo:</strong>
                        ${solicitud.tipo}
                    </p>

                    <button
                        class="btn btn-danger"
                        onclick="eliminarSolicitud(${indice})">

                        Eliminar

                    </button>

                </div>

            </div>
        `;

    });

    contador.textContent = solicitudes.length;

}

// =======================
// ELIMINAR REGISTRO
// =======================

function eliminarSolicitud(indice) {

    solicitudes.splice(indice, 1);

    renderizarSolicitudes();

}

// =======================
// REGISTRAR SOLICITUD
// =======================

formulario.addEventListener("submit", function (e) {

    e.preventDefault();

    const nombreValido = validarNombre();
    const descripcionValida = validarDescripcion();
    const tipoValido = validarTipo();

    if (!nombreValido || !descripcionValida || !tipoValido) {

        mensaje.className = "alert alert-danger mt-3";
        mensaje.textContent = "Corrija los errores antes de registrar.";
        mensaje.classList.remove("d-none");

        return;
    }

    mensaje.classList.add("d-none");

    spinner.classList.remove("d-none");

    setTimeout(() => {

    // Crear objeto
    const nuevaSolicitud = {

        nombre: nombre.value,
        descripcion: descripcion.value,
        tipo: tipo.value

    };

    // Guardar en el arreglo
    solicitudes.push(nuevaSolicitud);

    // Mostrar datos
    renderizarSolicitudes();

    formulario.reset();

    nombre.classList.remove("is-valid");
    descripcion.classList.remove("is-valid");
    tipo.classList.remove("is-valid");

    // Ocultar spinner
    spinner.classList.add("d-none");

    // Mostrar mensaje de éxito
    mensaje.className = "alert alert-success mt-3";
    mensaje.textContent = "Registro agregado correctamente.";
    mensaje.classList.remove("d-none");

}, 2000);

});

// Mostrar mensaje inicial
renderizarSolicitudes();