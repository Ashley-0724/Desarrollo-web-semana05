from flask_login import UserMixin


class User(UserMixin):

    def __init__(self, id, usuario, password):
        self.id = id
        self.usuario = usuario
        self.password = password