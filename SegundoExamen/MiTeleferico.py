
class Cabina:
    def __init__(self, nroCabina):
        self.nroCabina = nroCabina
        self.personas = []

    def agregar_persona(self, persona):
        self.personas.append(persona)

    def __repr__(self):
        return f"Cabina {self.nroCabina}: {self.personas}"


class Linea:
    def __init__(self, color):
        self.color = color
        self.fila_personas = []
        self.cabinas = []

    def agregar_persona_fila(self, persona):
        self.fila_personas.append(persona)

    def agregar_cabina(self, cabina):
        self.cabinas.append(cabina)

    def __repr__(self):
        return f"Línea {self.color} | Fila: {self.fila_personas} | Cabinas: {self.cabinas}"


class MiTeleferico:
    def __init__(self):
        self.lineas = {}

    def agregar_linea(self, linea):
        self.lineas[linea.color] = linea

    def agregar_persona_fila(self, color_linea, persona):
        self.lineas[color_linea].agregar_persona_fila(persona)

    def agregar_cabina(self, color_linea, cabina):
        self.lineas[color_linea].agregar_cabina(cabina)

    def __repr__(self):
        salida = ""
        for color, linea in self.lineas.items():
            salida += str(linea) + "\n"
        return salida

t = MiTeleferico()


amarilla = Linea("Amarillo")
roja = Linea("Rojo")

t.agregar_linea(amarilla)
t.agregar_linea(roja)


p1 = Persona("Juan", 26, 76)
p2 = Persona("Rodolfo", 32, 82)


t.agregar_persona_fila("Rojo", p1)
t.agregar_persona_fila("Rojo", p2)


c1 = Cabina(32)
c1.agregar_persona(p1)

t.agregar_cabina("Rojo", c1)

print(t)



 

