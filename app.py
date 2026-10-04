from flask import Flask, render_template, redirect, request, flash, url_for
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from psycopg2.extras import RealDictCursor

from conexion.conexion import obtener_conexion

from forms.producto_form import ProductoForm
from forms.cliente_form import ClienteForm
from forms.proveedor_form import ProveedorForm
from forms.facturacion_form import FacturacionForm
from forms.login_form import LoginForm
from forms.usuario_form import UsuarioForm

from models import User


app = Flask(__name__)

app.config["SECRET_KEY"] = "clave-secreta-proyecto"


login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"


@login_manager.user_loader
def load_user(user_id):

    conn = obtener_conexion()
    cursor = conn.cursor(cursor_factory=RealDictCursor)

    cursor.execute(
        """
        SELECT id, usuario, password
        FROM usuarios
        WHERE id = %s
        """,
        (user_id,)
    )

    user_data = cursor.fetchone()

    cursor.close()
    conn.close()

    if user_data:
        return User(
            user_data["id"],
            user_data["usuario"],
            user_data["password"]
        )

    return None


@app.route("/registro", methods=["GET", "POST"])
def registro():

    form = UsuarioForm()

    if form.validate_on_submit():

        conn = obtener_conexion()
        cursor = conn.cursor(cursor_factory=RealDictCursor)

        cursor.execute(
            "SELECT id FROM usuarios WHERE usuario = %s",
            (form.usuario.data,)
        )

        usuario_existente = cursor.fetchone()

        if usuario_existente:
            cursor.close()
            conn.close()

            flash("El usuario ya existe.", "danger")

            return render_template(
                "registro.html",
                form=form
            )

        password_hash = generate_password_hash(
            form.password.data
        )

        cursor.execute(
            """
            INSERT INTO usuarios (usuario, password)
            VALUES (%s, %s)
            """,
            (
                form.usuario.data,
                password_hash
            )
        )

        conn.commit()

        cursor.close()
        conn.close()

        flash(
            "Usuario registrado correctamente.",
            "success"
        )

        return redirect(url_for("login"))

    return render_template(
        "registro.html",
        form=form
    )


@app.route("/login", methods=["GET", "POST"])
def login():

    form = LoginForm()

    if form.validate_on_submit():

        conn = obtener_conexion()
        cursor = conn.cursor(cursor_factory=RealDictCursor)

        cursor.execute(
            """
            SELECT id, usuario, password
            FROM usuarios
            WHERE usuario = %s
            """,
            (form.usuario.data,)
        )

        user_data = cursor.fetchone()

        cursor.close()
        conn.close()

        if user_data and check_password_hash(
            user_data["password"],
            form.password.data
        ):

            user = User(
                user_data["id"],
                user_data["usuario"],
                user_data["password"]
            )

            login_user(user)

            return redirect(url_for("dashboard"))

        flash(
            "Usuario o contraseña incorrectos.",
            "danger"
        )

    return render_template(
        "login.html",
        form=form
    )


@app.route("/dashboard")
@login_required
def dashboard():

    return render_template("dashboard.html")


@app.route("/logout")
@login_required
def logout():

    logout_user()

    flash(
        "Sesión cerrada correctamente.",
        "success"
    )

    return redirect(url_for("login"))


@app.route("/")
def inicio():

    return render_template("index.html")


@app.route("/productos")
@login_required
def productos():

    nombre_sistema = "Sistema de Gestión de Productos"

    conn = obtener_conexion()
    cursor = conn.cursor(cursor_factory=RealDictCursor)

    cursor.execute(
        """
        SELECT
            p.id_producto,
            p.nombre,
            p.precio,
            p.stock,
            pr.nombre AS proveedor,
            c.nombre AS categoria
        FROM productos p
        LEFT JOIN proveedores pr
            ON p.id_proveedor = pr.id_proveedor
        LEFT JOIN categorias c
            ON p.id_categoria = c.id_categoria
        ORDER BY p.id_producto
        """
    )

    productos = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "productos.html",
        productos=productos,
        nombre_sistema=nombre_sistema
    )


@app.route("/productos/nuevo", methods=["GET", "POST"])
@login_required
def nuevo_producto():

    form = ProductoForm()

    conn = obtener_conexion()
    cursor = conn.cursor(cursor_factory=RealDictCursor)

    cursor.execute(
        """
        SELECT id_proveedor, nombre
        FROM proveedores
        ORDER BY nombre
        """
    )

    proveedores = cursor.fetchall()

    cursor.execute(
        """
        SELECT id_categoria, nombre
        FROM categorias
        ORDER BY nombre
        """
    )

    categorias = cursor.fetchall()

    cursor.close()
    conn.close()

    form.id_proveedor.choices = [
        (proveedor["id_proveedor"], proveedor["nombre"])
        for proveedor in proveedores
    ]

    form.id_categoria.choices = [
        (categoria["id_categoria"], categoria["nombre"])
        for categoria in categorias
    ]

    if form.validate_on_submit():

        conn = obtener_conexion()
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO productos
            (nombre, precio, stock, id_proveedor, id_categoria)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (
                form.nombre.data,
                form.precio.data,
                form.stock.data,
                form.id_proveedor.data,
                form.id_categoria.data
            )
        )

        conn.commit()

        cursor.close()
        conn.close()

        flash(
            "Producto registrado correctamente.",
            "success"
        )

        return redirect(url_for("productos"))

    return render_template(
        "formulario_producto.html",
        form=form
    )


@app.route("/productos/editar/<int:id>", methods=["GET", "POST"])
@login_required
def editar_producto(id):

    conn = obtener_conexion()
    cursor = conn.cursor(cursor_factory=RealDictCursor)

    cursor.execute(
        """
        SELECT
            id_producto,
            nombre,
            precio,
            stock,
            id_proveedor,
            id_categoria
        FROM productos
        WHERE id_producto = %s
        """,
        (id,)
    )

    producto = cursor.fetchone()

    cursor.execute(
        """
        SELECT id_proveedor, nombre
        FROM proveedores
        ORDER BY nombre
        """
    )

    proveedores = cursor.fetchall()

    cursor.execute(
        """
        SELECT id_categoria, nombre
        FROM categorias
        ORDER BY nombre
        """
    )

    categorias = cursor.fetchall()

    cursor.close()
    conn.close()

    if producto is None:

        flash(
            "Producto no encontrado.",
            "danger"
        )

        return redirect(url_for("productos"))

    form = ProductoForm()

    form.id_proveedor.choices = [
        (proveedor["id_proveedor"], proveedor["nombre"])
        for proveedor in proveedores
    ]

    form.id_categoria.choices = [
        (categoria["id_categoria"], categoria["nombre"])
        for categoria in categorias
    ]

    if form.validate_on_submit():

        conn = obtener_conexion()
        cursor = conn.cursor()

        cursor.execute(
            """
            UPDATE productos
            SET nombre = %s,
                precio = %s,
                stock = %s,
                id_proveedor = %s,
                id_categoria = %s
            WHERE id_producto = %s
            """,
            (
                form.nombre.data,
                form.precio.data,
                form.stock.data,
                form.id_proveedor.data,
                form.id_categoria.data,
                id
            )
        )

        conn.commit()

        cursor.close()
        conn.close()

        flash(
            "Producto actualizado correctamente.",
            "success"
        )

        return redirect(url_for("productos"))

    if request.method == "GET":

        form.nombre.data = producto["nombre"]
        form.precio.data = producto["precio"]
        form.stock.data = producto["stock"]
        form.id_proveedor.data = producto["id_proveedor"]
        form.id_categoria.data = producto["id_categoria"]

    return render_template(
        "formulario_producto.html",
        form=form,
        titulo="Editar producto"
    )


@app.route("/productos/eliminar/<int:id>", methods=["POST"])
@login_required
def eliminar_producto(id):

    conn = obtener_conexion()
    cursor = conn.cursor()

    cursor.execute(
        """
        DELETE FROM productos
        WHERE id_producto = %s
        """,
        (id,)
    )

    conn.commit()

    cursor.close()
    conn.close()

    flash(
        "Producto eliminado correctamente.",
        "success"
    )

    return redirect(url_for("productos"))


@app.route("/clientes")
@login_required
def clientes():

    clientes = [
        {
            "id": "001",
            "nombre": "Juan Pérez",
            "correo": "juan@gmail.com",
            "telefono": "0991234567"
        },
        {
            "id": "002",
            "nombre": "María González",
            "correo": "maria@gmail.com",
            "telefono": "0987654321"
        },
        {
            "id": "003",
            "nombre": "Carlos Rodríguez",
            "correo": "carlos@gmail.com",
            "telefono": "0976543210"
        },
        {
            "id": "004",
            "nombre": "Ana López",
            "correo": "ana@gmail.com",
            "telefono": "0965432109"
        }
    ]

    return render_template(
        "clientes.html",
        clientes=clientes
    )


@app.route("/clientes/nuevo", methods=["GET", "POST"])
@login_required
def nuevo_cliente():

    form = ClienteForm()

    if form.validate_on_submit():

        return render_template(
            "formulario_cliente.html",
            form=form,
            mensaje="Cliente procesado correctamente."
        )

    return render_template(
        "formulario_cliente.html",
        form=form
    )


@app.route("/proveedores")
@login_required
def proveedores():

    conn = obtener_conexion()
    cursor = conn.cursor(cursor_factory=RealDictCursor)

    cursor.execute(
        """
        SELECT
            id_proveedor,
            nombre,
            telefono,
            correo
        FROM proveedores
        ORDER BY id_proveedor
        """
    )

    proveedores = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "proveedores.html",
        proveedores=proveedores
    )


@app.route("/proveedores/nuevo", methods=["GET", "POST"])
@login_required
def nuevo_proveedor():

    form = ProveedorForm()

    if form.validate_on_submit():

        conn = obtener_conexion()
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO proveedores
            (nombre, telefono, correo)
            VALUES (%s, %s, %s)
            """,
            (
                form.nombre.data,
                form.telefono.data,
                form.correo.data
            )
        )

        conn.commit()

        cursor.close()
        conn.close()

        flash(
            "Proveedor registrado correctamente.",
            "success"
        )

        return redirect(url_for("proveedores"))

    return render_template(
        "formulario_proveedor.html",
        form=form
    )


@app.route("/facturacion")
@login_required
def facturacion():

    facturas = [
        {
            "numero": "F001",
            "cliente": "Juan Pérez",
            "fecha": "02/10/2026",
            "total": "150.00",
            "estado": "Pagada"
        },
        {
            "numero": "F002",
            "cliente": "María González",
            "fecha": "02/10/2026",
            "total": "250.00",
            "estado": "Pendiente"
        },
        {
            "numero": "F003",
            "cliente": "Carlos Rodríguez",
            "fecha": "01/10/2026",
            "total": "100.00",
            "estado": "Pagada"
        },
        {
            "numero": "F004",
            "cliente": "Ana López",
            "fecha": "30/09/2026",
            "total": "320.00",
            "estado": "Pendiente"
        }
    ]

    return render_template(
        "facturacion.html",
        facturas=facturas
    )


@app.route("/facturacion/nuevo", methods=["GET", "POST"])
@login_required
def nueva_factura():

    form = FacturacionForm()

    if form.validate_on_submit():

        return render_template(
            "formulario_facturacion.html",
            form=form,
            mensaje="Factura procesada correctamente."
        )

    return render_template(
        "formulario_facturacion.html",
        form=form
    )


if __name__ == "__main__":
    app.run(debug=True)
