"""Verifica recuperación y trazabilidad del ticket S01, sin Colab."""
import contextlib
import io
import json
import tempfile
import zipfile
from pathlib import Path

ruta = Path(__file__).resolve().parents[1] / "revision/s01-laboratorio.ipynb"
celdas = json.loads(ruta.read_text())["cells"]
codigo = lambda i: "".join(celdas[i]["source"])
env = {}
with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()) as salida:
    previo, tempfile.tempdir = tempfile.tempdir, tmp
    try:
        for i, celda in enumerate(celdas[:28]):
            if celda["cell_type"] != "code":
                continue
            texto = codigo(i)
            if i == 23:
                texto = texto.replace("AUTONOMO=False", "AUTONOMO=True").replace("N_AUTONOMO=137", "N_AUTONOMO=84").replace("LIMIT_AUTONOMO=29", "LIMIT_AUTONOMO=21").replace("CHUNK_AUTONOMO=17", "CHUNK_AUTONOMO=14")
                texto = texto.replace('{"paginas":None,"ultima_pagina":None,"bloques":None,"ultimo_bloque":None}', '{"paginas":4,"ultima_pagina":21,"bloques":6,"ultimo_bloque":14}')
            exec(compile(texto, f"Aula S01, celda {i}", "exec"), env)
        assert all(fila["coincide"] for fila in env["retro"])
        assert "Reducción: POR CORREGIR" in salida.getvalue() and "Paginación: POR CORREGIR" in salida.getvalue()
        exec(codigo(29), env)
        exec(codigo(31), env)
        assert env["validacion"]["modo"] == "guiado" and len(env["campos_pendientes"]) == 4
        parcial = codigo(25).replace("offset=None  # TODO ESTUDIANTE: calcula el desplazamiento de la página i.", "offset=i*limite")
        exec(parcial, env)
        assert env["evidencia_paginacion"] and not env["evidencia_construccion"]
        solucion = parcial.replace("            pass", "            acumulado[clave] = acumulado.get(clave, 0) + 1", 1)
        exec(solucion, env)
        exportar = codigo(31)
        env["TICKET_QA"] = {"ids_faltantes":30,"filas_repetidas":30,"evidencia_invariante":2,"limite_del_conteo":3}
        inicio, fin = exportar.index("BITACORA_ESTUDIANTE="), exportar.index("def registrar_bitacora")
        exec(exportar[:inicio] + "BITACORA_ESTUDIANTE=TICKET_QA\n" + exportar[fin:], env)
        with zipfile.ZipFile(env["ruta_evidencia"]) as archivado:
            assert archivado.testzip() is None
            resultado = json.loads(archivado.read("validacion.json"))
        assert resultado["modo"] == "autonomo_tecnico" and resultado["paquetes"] == 4
        assert resultado["estado_bitacora"] == "REGISTRADA_PARA_REVISION"
        assert resultado["defensa_pendiente"] and not resultado["aprendizaje_certificado"]
        for valor in (".","30",True,201):
            try:
                env["registrar_bitacora"]({**env["TICKET_QA"],"ids_faltantes":valor})
            except ValueError:
                pass
            else:
                raise AssertionError(f"Entrada inválida aceptada: {valor!r}")
        exec(codigo(25), env)
        assert not env["evidencia_paginacion"] and not env["evidencia_construccion"]
    finally:
        tempfile.tempdir = previo
print("OK: división exacta, 2 diagnósticos independientes, recuperación/ZIP, rechazo de texto, y limpieza de estados.")
