// Obtener elementos del formulario
const formulario = document.getElementById("formRegistro");
const nombre = document.getElementById("nombreRegistro");
const descripcion = document.getElementById("descripcion");
const tipo = document.getElementById("tipo");
const mensaje = document.getElementById("mensajeRegistro");
const lista = document.getElementById("lista");
const contador = document.getElementById("contador");

let totalRegistros = 0;

// Evento del formulario
formulario.addEventListener("submit", function (e) {

    // Evita que la página se recargue
    e.preventDefault();

    // Validación de campos
    if (
        nombre.value.trim() === "" ||
        descripcion.value.trim() === "" ||
        tipo.value === ""
    ) {

        mensaje.innerHTML = `
            <div class="alert alert-danger">
                Todos los campos son obligatorios.
            </div>
        `;

        return;
    }

    // Limpiar mensaje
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
    botonEliminar.className = "btn btn-danger";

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

    mensaje.innerHTML = `
        <div class="alert alert-success">
            Registro agregado correctamente.
        </div>
    `;
});