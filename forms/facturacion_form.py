from flask_wtf import FlaskForm
from wtforms import StringField, DateField, FloatField, SubmitField
from wtforms.validators import DataRequired, Length, NumberRange


class FacturacionForm(FlaskForm):

    numero = StringField(
        "Número de factura",
        validators=[
            DataRequired(),
            Length(min=2, max=20)
        ]
    )

    cliente = StringField(
        "Cliente",
        validators=[
            DataRequired(),
            Length(min=2, max=100)
        ]
    )

    fecha = DateField(
        "Fecha",
        validators=[
            DataRequired()
        ],
        format="%Y-%m-%d"
    )

    total = FloatField(
        "Total",
        validators=[
            DataRequired(),
            NumberRange(min=0)
        ]
    )

    estado = StringField(
        "Estado",
        validators=[
            DataRequired(),
            Length(min=3, max=30)
        ]
    )

    submit = SubmitField("Guardar")