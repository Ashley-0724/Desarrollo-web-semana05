// Obtener elementos del formulario
const formulario = document.getElementById("formRegistro");
const nombre = document.getElementById("nombreRegistro");
const descripcion = document.getElementById("descripcion");
const tipo = document.getElementById("tipo");
const mensaje = document.getElementById("mensajeRegistro");
const lista = document.getElementById("lista");
const contador = document.getElementById("contador");

const errorNombre = document.getElementById("errorNombre");
const errorDescripcion = document.getElementById("errorDescripcion");
const errorTipo = document.getElementById("errorTipo");

let totalRegistros = 0;

// =======================
// FUNCIONES DE VALIDACIÓN
// =======================

function validarNombre() {

    if (nombre.value.trim().length < 3) {

        nombre.classList.add("is-invalid");
        nombre.classList.remove("is-valid");

        errorNombre.textContent = "El nombre debe tener mínimo 3 caracteres.";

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

        errorDescripcion.textContent = "La descripción debe tener mínimo 10 caracteres.";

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

        errorTipo.textContent = "Seleccione un tipo.";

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
// ENVÍO DEL FORMULARIO
// =======================

formulario.addEventListener("submit", function (e) {

    e.preventDefault();

    const nombreValido = validarNombre();
    const descripcionValida = validarDescripcion();
    const tipoValido = validarTipo();

    if (!nombreValido || !descripcionValida || !tipoValido) {

        mensaje.innerHTML = `
            <div class="alert alert-danger">
                Corrija los errores antes de registrar.
            </div>
        `;

        return;
    }

    mensaje.innerHTML = "";

    // Crear tarjeta
    const tarjeta = document.createElement("div");
    tarjeta.className = "card mt-3 shadow";

    const cuerpo = document.createElement("div");
    cuerpo.className = "card-body";

    cuerpo.innerHTML = `
        <h5 class="card-title">${nombre.value}</h5>
        <p><strong>Descripción:</strong> ${descripcion.value}</p>
        <p><strong>Tipo:</strong> ${tipo.value}</p>
    `;

    // Botón eliminar
    const botonEliminar = document.createElement("button");
    botonEliminar.textContent = "Eliminar";
    botonEliminar.className = "btn btn-danger mt-2";

    botonEliminar.addEventListener("click", function () {

        tarjeta.remove();

        totalRegistros--;

        contador.textContent = totalRegistros;

    });

    cuerpo.appendChild(botonEliminar);

    tarjeta.appendChild(cuerpo);

    lista.appendChild(tarjeta);

    totalRegistros++;

    contador.textContent = totalRegistros;

    formulario.reset();

    nombre.classList.remove("is-valid");
    descripcion.classList.remove("is-valid");
    tipo.classList.remove("is-valid");

    mensaje.innerHTML = `
        <div class="alert alert-success">
            Registro agregado correctamente.
        </div>
    `;

});