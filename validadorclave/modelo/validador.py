from abc import ABC, abstractmethod

class ReglaValidacion(ABC):
    def __init__(self, longitud_esperada):
        self._longitud_esperada = longitud_esperada

class ReglaValidacionGanimedes:
    pass

class ReglaValidacionCalisto:
    pass

class Validador:
    def __init__(self, regla: ReglaValidacion):
        self.regla = regla

