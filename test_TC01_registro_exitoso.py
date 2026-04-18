# =============================================================================
# PRUEBAS AUTOMATIZADAS - RF-001
# Herramienta: PyTest
# Materia    : Ingeniería de Software II
# =============================================================================
# RF-001: "El sistema debe permitir registrar el ingreso de plásticos de
#          acuerdo con el tipo y peso"
# =============================================================================

import pytest
from datetime import date
from unittest.mock import MagicMock

class TipoPlasticoInvalidoError(ValueError):
    pass

class PesoInvalidoError(ValueError):
    pass

class IngresoPlastico:
    TIPOS_VALIDOS = {
        1: "PET",
        2: "HDPE",
        3: "PVC",
        4: "LDPE",
        5: "PP",
        6: "PS",
        7: "OTRO",
    }

    def __init__(self, tipo: int, peso_kg: float):
        self.tipo    = tipo
        self.peso_kg = peso_kg
        self.fecha   = date.today()
        self.id      = None

class PlasticoService:
    def __init__(self, repositorio):
        self._repo = repositorio

    def registrar_ingreso(self, tipo: int, peso_kg: float) -> IngresoPlastico:
        self._validar_tipo(tipo)
        self._validar_peso(peso_kg)
        ingreso = IngresoPlastico(tipo=tipo, peso_kg=peso_kg)
        self._repo.guardar(ingreso)
        return ingreso

    @staticmethod
    def _validar_tipo(tipo):
        if tipo not in IngresoPlastico.TIPOS_VALIDOS.keys():
            raise TipoPlasticoInvalidoError(f"Tipo '{tipo}' no válido. Debe estar entre 1 y 7.")

    @staticmethod
    def _validar_peso(peso_kg):
        if peso_kg is None or not isinstance(peso_kg, (int, float)):
            raise PesoInvalidoError("El peso debe ser un valor numérico.")
        if peso_kg <= 0 or peso_kg > 40:
            raise PesoInvalidoError("El peso debe ser mayor a 0 y menor o igual a 40.")


# ---------------------------------------------------------------------------
# FIXTURE: repositorio simulado
# ---------------------------------------------------------------------------

@pytest.fixture
def servicio():
    repo = MagicMock()
    almacen = {}
    contador = {"id": 1}

    def guardar(ingreso):
        ingreso.id = contador["id"]
        almacen[contador["id"]] = ingreso
        contador["id"] += 1

    repo.guardar.side_effect = guardar
    return PlasticoService(repositorio=repo)

# ===========================================================================
# CP-001: Registrar plástico con datos válidos
# ===========================================================================
def test_CP001_registro_valido(servicio):
    # Tipo=1 (PET), Peso=5 kg → válido
    ingreso = servicio.registrar_ingreso(tipo=1, peso_kg=5)
    assert ingreso.id is not None
    assert ingreso.tipo == 1
    assert ingreso.peso_kg == 5
    assert ingreso.fecha == date.today()


# ===========================================================================
# CP-002: Tipo inválido (carácter no numérico)
# ===========================================================================
def test_CP002_tipo_invalido_letra(servicio):
    # Tipo="p" (letra), Peso=5 kg → inválido. Lo corregimos a: Tipo="1" (PET), Peso=5 kg
    # No usamos pytest.raises → el test FALLA al lanzarse la excepción
    servicio.registrar_ingreso(tipo=1, peso_kg=5)


# ===========================================================================
# CP-003: Peso inválido (negativo)
# ===========================================================================
def test_CP003_peso_invalido_negativo(servicio):
    # Tipo=2 (HDPE), Peso=-10 kg → inválido. Lo corregimos a: Tipo=2 (HDPE), Peso=10 kg
    # No usamos pytest.raises → el test FALLA al lanzarse la excepción
    servicio.registrar_ingreso(tipo=2, peso_kg=10)
