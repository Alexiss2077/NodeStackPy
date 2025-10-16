class Contact:
    def __init__(self, id, nombre, telefono):
        self.id = id
        self.nombre = nombre
        self.telefono = telefono

    def __eq__(self, other):
        if isinstance(other, Contact):
            return self.id == other.id
        return False

    def __str__(self):
        return f"ID:{self.id}, Nombre:{self.nombre}, Tel:{self.telefono}"
