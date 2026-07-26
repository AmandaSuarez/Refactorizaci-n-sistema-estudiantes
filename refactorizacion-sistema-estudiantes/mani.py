# main.py - Refactorizado y Orientado a Objetos
class Estudiante:
    def __init__(self, nombre: str, nota1: float, nota2: float, nota3: float):
        self.nombre = nombre
        self.nota1 = nota1
        self.nota2 = nota2
        self.nota3 = nota3
        self.validar_datos()
        self.suma = self.calcular_suma()
        self.estado = self.determinar_estado()

    def validar_datos(self):
        if not self.nombre or self.nombre.strip() == "":
            raise ValueError("Nombre incorrecto")
        for nota in [self.nota1, self.nota2, self.nota3]:
            if nota < 0 or nota > 10:
                raise ValueError("Nota incorrecta")

    def calcular_suma(self) -> float:
        return self.nota1 + self.nota2 + self.nota3

    def determinar_estado(self) -> str:
        # Regla actual: >= 24 es APROBADO
        return "APROBADO" if self.suma >= 24 else "REPROBADO"

    def a_diccionario(self) -> dict:
        return {
            "nombre": self.nombre,
            "nota1": self.nota1,
            "nota2": self.nota2,
            "nota3": self.nota3,
            "suma": self.suma,
            "estado": self.estado
        }


class SistemaRegistro:
    def __init__(self):
        self.estudiantes = []

    def registrar_estudiante(self, nombre: str, nota1: float, nota2: float, nota3: float) -> bool:
        try:
            estudiante = Estudiante(nombre, nota1, nota2, nota3)
            self.estudiantes.append(estudiante)
            print("Estudiante registrado")
            return True
        except ValueError as e:
            print(e)
            return False

    def listar_estudiantes(self):
        if not self.estudiantes:
            print("No existen estudiantes")
            return
        print("LISTA DE ESTUDIANTES")
        for e in self.estudiantes:
            d = e.a_diccionario()
            print(d["nombre"], d["nota1"], d["nota2"], d["nota3"], d["suma"], d["estado"])

    def buscar_estudiante(self, nombre: str):
        encontrados = [e for e in self.estudiantes if e.nombre == nombre]
        if encontrados:
            for e in encontrados:
                d = e.a_diccionario()
                print(d["nombre"], d["nota1"], d["nota2"], d["nota3"], d["suma"], d["estado"])
        else:
            print("Estudiante no encontrado")


if __name__ == "__main__":
    sistema = SistemaRegistro()
    sistema.registrar_estudiante("Ana", 8, 8, 8)
    sistema.registrar_estudiante("Luis", 6, 6, 6)
    sistema.registrar_estudiante("Carlos", 10, 9, 8)
    sistema.listar_estudiantes()
    sistema.buscar_estudiante("Ana")