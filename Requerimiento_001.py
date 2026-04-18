"""
=============================================================================
RF-001: El sistema debe permitir registrar el ingreso de plásticos de
        acuerdo con el tipo, peso y fecha.
=============================================================================
Autor  : Estudiante de Ing. en Informática
Versión: 2.0
- Sin límite máximo de peso
- La fecha se registra automáticamente con la fecha actual del sistema
=============================================================================
"""

from datetime import date


# ---------------------------------------------------------------------------
# 1. CONSTANTES
# ---------------------------------------------------------------------------

TIPOS_VALIDOS = {
    "1": "PET",
    "2": "HDPE",
    "3": "PVC",
    "4": "LDPE",
    "5": "PP",
    "6": "PS",
    "7": "OTRO",
}


# ---------------------------------------------------------------------------
# 2. ALMACENAMIENTO EN MEMORIA
#    En un proyecto real esto sería una base de datos (SQLite, MySQL, etc.)
# ---------------------------------------------------------------------------

ingresos = []
_contador_id = 0


# ---------------------------------------------------------------------------
# 3. FUNCIONES DE VALIDACIÓN
# ---------------------------------------------------------------------------

def validar_tipo(texto: str) -> str:
    """
    Recibe la clave elegida ('1'–'7') y devuelve el nombre del tipo.
    Lanza ValueError si la clave no existe.
    """
    texto = texto.strip()
    if texto not in TIPOS_VALIDOS:
        raise ValueError(
            f"Opción '{texto}' no válida. Elija un número del 1 al {len(TIPOS_VALIDOS)}."
        )
    return TIPOS_VALIDOS[texto]


def validar_peso(texto: str) -> float:
    """
    Convierte el texto a float y verifica que sea un valor positivo.
    No hay límite máximo.
    Lanza ValueError si no es numérico o si es <= 0.
    """
    try:
        peso = float(texto.strip().replace(",", "."))
    except ValueError:
        raise ValueError("El peso debe ser un número (ej: 12.5).")

    if peso <= 0:
        raise ValueError("El peso debe ser mayor que cero.")

    return peso


# ---------------------------------------------------------------------------
# 4. LÓGICA DE NEGOCIO
# ---------------------------------------------------------------------------

def registrar_ingreso(tipo: str, peso_kg: float) -> dict:
    """
    Crea un registro de ingreso. La fecha se toma automáticamente
    del sistema (fecha actual).
    Retorna el registro creado como diccionario.
    """
    global _contador_id
    _contador_id += 1

    registro = {
        "id"      : _contador_id,
        "tipo"    : tipo,
        "peso_kg" : peso_kg,
        "fecha"   : date.today(),       # fecha definida automáticamente
    }
    ingresos.append(registro)
    return registro


def listar_ingresos() -> list:
    """Retorna todos los ingresos registrados."""
    return ingresos


# ---------------------------------------------------------------------------
# 5. FUNCIONES DE INTERFAZ (consola)
# ---------------------------------------------------------------------------

def mostrar_menu_tipos() -> None:
    print("\n  Tipos de plástico disponibles:")
    for clave, nombre in TIPOS_VALIDOS.items():
        print(f"    {clave}. {nombre}")


def pedir_dato(mensaje: str, validador) -> object:
    """
    Solicita un dato en bucle hasta que sea válido.
    Muestra el error si la validación falla.
    """
    while True:
        entrada = input(mensaje)
        try:
            return validador(entrada)
        except ValueError as e:
            print(f"  ⚠ Error: {e}")


def mostrar_registro(registro: dict) -> None:
    print("\n  ✔ Ingreso registrado exitosamente:")
    print(f"    ID     : {registro['id']}")
    print(f"    Tipo   : {registro['tipo']}")
    print(f"    Peso   : {registro['peso_kg']:.3f} kg")
    print(f"    Fecha  : {registro['fecha'].strftime('%d/%m/%Y')}")


def mostrar_tabla_ingresos() -> None:
    if not ingresos:
        print("\n  No hay ingresos registrados aún.")
        return

    encabezado = f"  {'ID':>4}  {'Tipo':<6}  {'Peso (kg)':>12}  {'Fecha':<12}"
    separador  = "  " + "-" * (len(encabezado) - 2)

    print(f"\n{encabezado}")
    print(separador)
    for r in ingresos:
        print(
            f"  {r['id']:>4}  {r['tipo']:<6}  "
            f"{r['peso_kg']:>12.3f}  {r['fecha'].strftime('%d/%m/%Y'):<12}"
        )
    print(separador)
    print(f"  Total de registros: {len(ingresos)}")


# ---------------------------------------------------------------------------
# 6. MENÚ PRINCIPAL
# ---------------------------------------------------------------------------

def menu_principal() -> None:
    opciones = {
        "1": ("Registrar ingreso de plástico", flujo_registrar),
        "2": ("Ver todos los ingresos"        , flujo_listar   ),
        "3": ("Salir"                          , None           ),
    }

    while True:
        print("\n" + "=" * 45)
        print("  SISTEMA DE INGRESO DE PLÁSTICOS")
        print("=" * 45)
        for clave, (desc, _) in opciones.items():
            print(f"  {clave}. {desc}")
        print("=" * 45)

        opcion = input("  Seleccione una opción: ").strip()

        if opcion not in opciones:
            print("  ⚠ Opción no válida. Intente de nuevo.")
            continue

        descripcion, accion = opciones[opcion]

        if accion is None:
            print("\n  Hasta luego.\n")
            break

        accion()


def flujo_registrar() -> None:
    """Guía al usuario para registrar un ingreso (tipo y peso)."""
    print("\n--- REGISTRAR INGRESO ---")

    mostrar_menu_tipos()
    tipo = pedir_dato("  Ingrese el número del tipo de plástico: ", validar_tipo)
    peso = pedir_dato("  Ingrese el peso en kg (ej: 12.5): ", validar_peso)

    registro = registrar_ingreso(tipo, peso)
    mostrar_registro(registro)


def flujo_listar() -> None:
    """Muestra todos los ingresos en formato de tabla."""
    print("\n--- LISTADO DE INGRESOS ---")
    mostrar_tabla_ingresos()


# ---------------------------------------------------------------------------
# 7. PUNTO DE ENTRADA
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    menu_principal()