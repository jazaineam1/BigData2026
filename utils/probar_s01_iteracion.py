"""Verifica recuperación y trazabilidad del ticket S01, sin Colab."""
import contextlib
import io
import json
import os
import sys
from types import ModuleType, SimpleNamespace
from unittest.mock import patch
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
        assert {x["estado"] for x in env["validacion"]["retroalimentacion_ticket"].values()} == {"PENDIENTE"}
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
        assert resultado["retroalimentacion_ticket"] == {campo: {"estado": "COINCIDE"} for campo in env["TICKET_QA"]}
        env["TICKET_ERRADO_QA"] = {"ids_faltantes":1,"filas_repetidas":None,"evidencia_invariante":2,"limite_del_conteo":1}
        exec(exportar[:inicio] + "BITACORA_ESTUDIANTE=TICKET_ERRADO_QA\n" + exportar[fin:], env)
        with zipfile.ZipFile(env["ruta_evidencia"]) as archivado:
            assert archivado.testzip() is None
            errado = json.loads(archivado.read("validacion.json"))
        assert errado["modo"] == "autonomo_tecnico" and errado["defensa_pendiente"] and not errado["aprendizaje_certificado"]
        assert [errado["retroalimentacion_ticket"][k]["estado"] for k in env["TICKET_ERRADO_QA"]] == [
            "REVISAR","PENDIENTE","COINCIDE","REVISAR"]
        assert all("pista" in x for x in errado["retroalimentacion_ticket"].values() if x["estado"]=="REVISAR")
        anterior = env["ruta_evidencia"]
        variante = codigo(23).replace("AUTONOMO=False", "AUTONOMO=True").replace("N_AUTONOMO=137", "N_AUTONOMO=85")
        variante = variante.replace('{"paginas":None,"ultima_pagina":None,"bloques":None,"ultimo_bloque":None}',
                                    '{"paginas":3,"ultima_pagina":27,"bloques":5,"ultimo_bloque":17}')
        exec(variante, env)
        exec(exportar, env)
        assert env["validacion"]["modo"] == "guiado"
        assert env["validacion"]["pasos_pendientes_reto"] == ["A8.2", "A8.3"]
        assert anterior.is_file()
        exec(solucion, env)
        exec(exportar, env)
        assert env["validacion"]["pasos_pendientes_reto"] == ["A8.3"]
        exec(codigo(27), env)
        exec(exportar, env)
        assert env["validacion"]["modo"] == "autonomo_tecnico"
        assert env["decisiones_s01"][0]["N"] == 85
        assert env["validacion"]["pasos_pendientes_reto"] == []
        codigo_descarga = "".join(next(c["source"] for c in celdas if c["id"] == "s01-descarga"))
        llamadas = []
        colab = ModuleType("google.colab")
        colab.files = SimpleNamespace(download=llamadas.append)
        activa = codigo_descarga.replace("DESCARGAR = False", "DESCARGAR = True")
        with patch.dict(sys.modules, {"google.colab": colab}):
            exec(codigo_descarga, env)
            assert not llamadas
            exec(activa, env)
            assert llamadas == [str(env["ruta_evidencia"])]
        with patch.dict(sys.modules, {"google.colab": colab}):
            for nombre, volver_a_ejecutar in (("A8.1", variante), ("A8.2", solucion), ("A8.3", codigo(27)), ("ZIP parcial", codigo(29))):
                anterior = env["ruta_evidencia"]
                llamadas.clear()
                exec(volver_a_ejecutar, env)
                exec(activa, env)
                assert not llamadas and anterior.is_file(), nombre
                exec(exportar, env)
                assert env["ruta_evidencia"] != anterior
                exec(activa, env)
                assert llamadas == [str(env["ruta_evidencia"])], nombre
            llamadas.clear()
            try:
                exec(exportar.replace('"ids_faltantes": None', '"ids_faltantes": True'), env)
            except ValueError:
                pass
            else:
                raise AssertionError("Un ticket inválido no debería habilitar la descarga")
            exec(activa, env)
            assert not llamadas
        exec(exportar, env)
        original = env["ruta_evidencia"]
        corrupto = original.with_name("prueba-interno-danado.zip")
        with zipfile.ZipFile(original) as bueno, zipfile.ZipFile(corrupto,"w") as malo:
            for nombre in bueno.namelist():
                malo.writestr(nombre,b"no es un ZIP" if nombre=="datos/caso_1.zip" else bueno.read(nombre))
        with zipfile.ZipFile(corrupto) as z:
            assert z.testzip() is None
        try:
            env["verificar_zip_entrega"](corrupto)
        except ValueError as exc:
            assert "dañado" in str(exc)
        else:
            raise AssertionError("No detectó el ZIP interno dañado")
        plan = {"schema":"s01-plan-v1","cases":[]}
        from collections import Counter
        for N,L,C in ((41,41,40),(41,42,40),(41,41,39),(42,41,40)):
            filas=env["CORPUS"][:N]
            plan["cases"].append({"N":N,"L":L,"C":C,"pages":(N+L-1)//L,"lastPage":N%L or L,
              "blocks":(N+C-1)//C,"lastBlock":N%C or C,"ids":[r["id_proceso"] for r in filas],
              "counts":[list(par) for par in Counter(r["entidad"] for r in filas).items()]})
        archivo=Path(tmp)/"s01-plan.json"
        def repetir_con_plan(ruta):
            codigo_plan=codigo(27).replace('PLAN_PRESENTACION=""',f"PLAN_PRESENTACION={str(ruta)!r}")
            exec(codigo_plan, env)
            return env["resultado_plan_s01"]["estado"]
        assert repetir_con_plan(archivo)=="PLAN_INVALIDO"
        archivo.write_text(json.dumps(plan))
        assert repetir_con_plan(archivo)=="PLAN_NO_COINCIDE"
        codigo_base=variante.replace("N_AUTONOMO=85","N_AUTONOMO=41").replace("LIMIT_AUTONOMO=29","LIMIT_AUTONOMO=41").replace("CHUNK_AUTONOMO=17","CHUNK_AUTONOMO=40")
        exec(codigo_base,env)
        assert repetir_con_plan(archivo)=="PLAN_COMPATIBLE"
        for campo, valor in (("pages",True),("lastBlock",1.0)):
            copia_plan=json.loads(json.dumps(plan))
            copia_plan["cases"][0][campo]=valor
            archivo.write_text(json.dumps(copia_plan))
            assert repetir_con_plan(archivo)=="PLAN_INVALIDO", (campo,valor)
        exec(codigo(27), env)
        assert env["resultado_plan_s01"]["estado"]=="PLAN_NO_APORTADO"
        exec(exportar,env)
        cwd = Path.cwd()
        try:
            os.chdir(tmp)
            with patch.dict(sys.modules, {"google.colab": None}):
                exec(activa, env)
            assert env["copia"].read_bytes() == env["ruta_evidencia"].read_bytes()
        finally:
            os.chdir(cwd)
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
print("OK: división exacta, 2 diagnósticos independientes, recuperación/ZIP, rechazo de texto, limpieza de estados, reanudación, plan estricto, rechazo de ZIP interno dañado y descarga vigente (Colab simulado y Jupyter local).")
