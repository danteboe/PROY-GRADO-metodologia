"""Demostración con cursos ficticios generados en memoria."""
import pandas as pd
from src.internationalization import extract_mobility_events, student_participation


def test_cursos_y_personas():
    n = 120
    cursos = pd.DataFrame({
        "CODIGO_ESTUDIANTE_ANOM": [f"demo-{i}" for i in range(n)] * 3,
        "PERIODO": [202210] * n + [202310] * n + [202410] * n,
        "CODIGO_CURSO": "DEMO",
        "NOMBRE_CURSO": ["INTERCAMBIO NACIONAL"] * n
                        + ["VIAJE INTERNACIONAL"] * n + ["STUDY ABROAD"] * n,
        "ESTATUS": "Ejemplo",
        "CODIGO_CAMPUS": "Demo",
        "RESULTADO": "Ejemplo",
        "NUMERO_CREDITOS": 3,
        "NIVEL_ACADEMICO_ESTUDIANTE": "Pregrado",
    })
    eventos = extract_mobility_events(cursos)
    personas = student_participation(eventos)
    assert len(eventos) == 2 * n
    assert len(personas) == n
    assert personas["PRIMER_ANIO_MOVILIDAD"].eq(2023).all()
    assert personas["N_EVENTOS_MOVILIDAD"].eq(2).all()
