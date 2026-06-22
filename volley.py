class Persona:
    def __init__(self, nombre, edad, genero):
        self.nombre = nombre
        self.edad = edad
        self.genero = genero

    def entrenar(self):
        print(f"{self.nombre} está entrenando.")


class Arbitro(Persona):
    def __init__(self, nombre, edad, genero, experiencia, nivel, puntos=0):
        super().__init__(nombre, edad, genero)
        self.experiencia = experiencia
        self.nivel = nivel
        self.__puntos = puntos  

    def __sancionar(self): 
        print(f"El árbitro {self.nombre} ha sancionado una falta.")

    def __validar_punto(self): 
        print(f"El árbitro {self.nombre} valida el punto.")

    def entrenar(self):
        print(f"El árbitro {self.nombre} entrena su capacidad de observación.")

    def mostrar_puntos(self):
        print(f"Puntos del árbitro {self.nombre}: {self.__puntos}")


class Jugador(Persona):
    def __init__(self, nombre, edad, genero, nacionalidad, posicion, puntos, numero_identificador):
        super().__init__(nombre, edad, genero)
        self.nacionalidad = nacionalidad
        self.posicion = posicion
        self.__puntos = puntos   # atributo privado
        self.numero_identificador = numero_identificador

    def __anotar(self):
        self.__puntos += 1
        print(f"{self.nombre} anotó un punto. Total: {self.__puntos}")

    def __bloquear(self):
        print(f"{self.nombre} realizó un bloqueo exitoso.")

    def entrenar(self):
        print(f"El jugador {self.nombre} está entrenando su técnica.")

    def mostrar_puntos(self):
        print(f"Puntos de {self.nombre}: {self.__puntos}")

jugador1 = Jugador("Carlos", 25, "Masculino", "Colombiano", "Delantero", 0, 10)
