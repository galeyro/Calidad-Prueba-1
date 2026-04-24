from __future__ import annotations

import pytest

from utils.gestor import buscar_por_id, filtrar_por_ciudad, ordenar_por_edad
from utils.lector_csv import cargar_csv


@pytest.fixture(scope="module")
def datos_clientes():
    return cargar_csv("data/clientes.csv")


def test_buscar_por_id_valido(datos_clientes) -> None:
    """Debe encontrar un cliente cuando el ID existe."""
    df, _ = datos_clientes
    resultado = buscar_por_id(df, 1215)

    print(f"\n[Busqueda ID valido] Filas encontradas: {len(resultado)}")
    if not resultado.empty:
        cliente = resultado.iloc[0]
        print(
            f"[Busqueda ID valido] Cliente encontrado: "
            f"id={cliente['id']}, nombre={cliente['nombre']}, ciudad={cliente['ciudad']}"
        )

    assert not resultado.empty, "Se esperaba encontrar al menos un cliente con ID 1215."
    assert resultado.iloc[0]["nombre"] == "Roberto López", (
        "El cliente encontrado para el ID 1215 no coincide con el nombre esperado."
    )


def test_buscar_por_id_inexistente(datos_clientes) -> None:
    """Debe devolver resultado vacio cuando el ID no existe."""
    df, _ = datos_clientes
    resultado = buscar_por_id(df, 999999)

    print(f"\n[Busqueda ID inexistente] Filas encontradas: {len(resultado)}")

    assert resultado.empty, "No deberian existir clientes para el ID 999999."


def test_filtrar_por_ciudad_ignora_mayusculas(datos_clientes) -> None:
    """Debe devolver la misma cantidad de resultados para 'quito' y 'Quito'."""
    df, _ = datos_clientes
    resultado_minusculas = filtrar_por_ciudad(df, "quito")
    resultado_mayusculas = filtrar_por_ciudad(df, "Quito")

    print(
        f"\n[Filtro por ciudad] Quito en minusculas: {len(resultado_minusculas)} | "
        f"Quito con mayuscula: {len(resultado_mayusculas)}"
    )

    assert not resultado_minusculas.empty, "Se esperaban clientes asociados a la ciudad Quito."
    assert len(resultado_minusculas) == len(resultado_mayusculas), (
        "La busqueda por ciudad deberia ignorar diferencias entre mayusculas y minusculas."
    )
    assert (resultado_minusculas["ciudad"] == "Quito").all(), (
        "Las ciudades filtradas deberian quedar normalizadas como 'Quito'."
    )


def test_ordenar_por_edad(datos_clientes) -> None:
    """Debe ordenar los clientes de menor a mayor edad."""
    df, _ = datos_clientes
    resultado = ordenar_por_edad(df)

    edades = resultado["edad"].tolist()
    print(
        f"\n[Orden por edad] Primera edad: {edades[0]} | "
        f"Ultima edad: {edades[-1]} | Total registros: {len(edades)}"
    )

    assert edades == sorted(edades), (
        "Los clientes no quedaron ordenados de menor a mayor edad."
    )


def test_lector_descarta_registros_invalidos(datos_clientes) -> None:
    """Debe excluir registros invalidos y no exponer la columna extra."""
    df, errores = datos_clientes

    total_descartados = sum(error.startswith("Fila ") for error in errores)
    print(
        f"\n[Lector CSV] Registros validos: {len(df)} | "
        f"Registros descartados: {total_descartados}"
    )

    assert not df.empty, "La carga del CSV no deberia devolver un DataFrame vacio."
    assert "extra" not in df.columns, "La columna 'extra' no debe renderizarse ni exponerse."
    assert any(
        "columna extra contiene un valor no permitido" in error
        for error in errores
    ), "Se esperaba al menos un error asociado a valores no permitidos en la columna extra."
