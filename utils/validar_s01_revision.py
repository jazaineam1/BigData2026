#!/usr/bin/env python3
"""Validación manual S01; sin GitHub Actions, sin red y sin alterar materiales oficiales."""
import argparse, ast, json, tempfile, os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REV = ROOT / "revision"
read = lambda p: json.loads(p.read_text(encoding="utf-8"))
parser = argparse.ArgumentParser()
execution = parser.add_mutually_exclusive_group()
execution.add_argument("--execute", action="store_true", help="Ejecutar todas las celdas con nbclient")
execution.add_argument("--core", action="store_true", help="Ejecutar solo el núcleo hasta el apéndice y QA autónoma")
parser.add_argument("--browser", action="store_true", help="Comprobar Chrome/Chromium con Playwright")
parser.add_argument("--direct", action="store_true",
    help="Con --core o --execute, ejecutar Python por celdas cuando no se permita iniciar Jupyter")
parser.add_argument("--browser-interaction", action="store_true",
    help="Comprobar navegación e interacción en navegador; informar desplazamiento interno sin certificar el ajuste visual")
args = parser.parse_args()
if args.direct and not (args.core or args.execute):
    parser.error("--direct requiere --core o --execute")
slides = read(REV / "s01-source.json")
nb = read(REV / "s01-laboratorio.ipynb")
corpus = read(ROOT / "Datos/tc2_corpus_2026.json")["documentos"]
gate = read(REV / "s01-calidad.json")
teaching = [s for s in slides if s[1] != "Pausa"]
assert len(slides) == 26 and len(teaching) == 25 and sum(s[0] for s in slides) == 159
assert [sum(x[0] for x in slides[:i]) for i in (11,12,23,24,25,26)] == [48,58,115,140,154,159]
assert all(len(s)>11 and s[11] and all(u["title"] and u["paragraphs"] for u in s[11]) for s in teaching)
assert len({c["id"] for c in nb["cells"]}) == len(nb["cells"])
assert len(nb["cells"])>=44 and sum(c["cell_type"]=="code" for c in nb["cells"])>=24
assert len({s[10]["question"] for s in teaching}) == 25
assert all(len(s[10]["choices"]) == len(s[10]["feedback"]) == 3 and 0 <= s[10]["correct"] < 3 for s in teaching)
assert all(any(c.get("id") == "s01-" + s[9].lower() for c in nb["cells"]) for s in teaching)
cells = {c["id"]: c for c in nb["cells"]}
fixture = ast.parse("".join(cells["s01-fixture"]["source"]))
assign = next(x for x in fixture.body if isinstance(x, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "CORPUS" for t in x.targets))
embedded = json.loads(ast.literal_eval(assign.value.args[0]))
assert embedded == corpus and len(corpus) == len({r["id_proceso"] for r in corpus}) == 200
for c in nb["cells"]:
    if c["cell_type"] == "code":
        compile("".join(c["source"]), c["id"], "exec")
assert "CONSULTA_VIVA=False" in "".join(cells["s01-http"]["source"])
assert gate["state"] == "NO_APROBADA" and not gate["next_session_unlocked"]
print("OK estática: 25 pantallas, 159 min, 25 comprobaciones, corpus exacto, sintaxis Python y puerta cerrada.")

if args.execute or args.core:
    import nbformat
    from nbclient import NotebookClient
    with tempfile.TemporaryDirectory(prefix="qa_s01_") as tmp:
        previous = os.environ.get("TMPDIR")
        os.environ["TMPDIR"] = tmp
        try:
            book = nbformat.read(REV / "s01-laboratorio.ipynb", as_version=4)
            nbformat.validate(book)
            if args.core:
                stop=next(i for i,c in enumerate(book.cells) if c.id=="s01-apendice")
                book.cells=book.cells[:stop]
            book.cells.append(nbformat.v4.new_code_cell('''# Prueba QA añadida solo al cuaderno en memoria, no al archivo docente.\nfor N,l,c in [(41,7,6),(137,29,17),(199,45,40)]:\n    p=(N+l-1)//l; b=(N+c-1)//c\n    h={"paginas":p,"ultima_pagina":N-(p-1)*l,"bloques":b,"ultimo_bloque":N-(b-1)*c}\n    a1,a2,retro,igual=reto_s01(N,l,c,h)\n    assert igual and all(x["coincide"] for x in retro)\n    assert empaquetar_s01(a1,HASH_SNAPSHOT).is_file() and empaquetar_s01(a2,HASH_SNAPSHOT).is_file()\n    casos=comparar_decisiones(N,l,c)\n    assert len(casos)==4 and len({r["hash_raw"] for r in casos[:3]})==1\n    assert casos[3]["hash_raw"]!=casos[0]["hash_raw"]\n    plan={"schema":"s01-plan-v1","cases":[]}\n    for r in casos:\n        a=CORPUS[:r["N"]]\n        plan["cases"].append({"N":r["N"],"L":r["L"],"C":r["C"],"pages":r["paginas"],"lastPage":r["ultima_pagina"],"blocks":r["bloques"],"lastBlock":r["ultimo_bloque"],"ids":[x["id_proceso"] for x in a],"counts":[list(x) for x in Counter(x["entidad"] for x in a).items()]})\n    assert contrastar_plan_s01(plan)["estado"]=="PLAN_VALIDO_SIN_EJECUCION"
    assert contrastar_plan_s01(plan, casos[0])["estado"]=="PLAN_COMPATIBLE"
    for k, distinto in (("N", N+1), ("L", l+1), ("C", c+1)):
        desajuste = contrastar_plan_s01(plan, {**casos[0], k:distinto})
        assert desajuste["estado"]=="PLAN_NO_COINCIDE"
        assert desajuste["diferencias"]==[{
            "campo":k,"nombre":{"N":"número de procesos","L":"límite por página","C":"tamaño del bloque"}[k],
            "plan":casos[0][k],"cuaderno":distinto}]
        assert "Iguala" in desajuste["accion"]\n    plan["cases"][0]["ids"].reverse()\n    try: contrastar_plan_s01(plan)\n    except ValueError: pass\n    else: raise AssertionError("Plan alterado aceptado")\n    assert validar_construccion(CORPUS[:N],c,lambda filas,tam:dict(Counter(x["entidad"] for x in filas)))["filas"]==N\n    assert validar_paginacion_estudiante(CORPUS[:N],l,lambda filas,limite:[filas[i:i+limite] for i in range(0,len(filas),limite)])["filas"]==N\nfor corte, esperado in [(84,(4,21,6,14)),(85,(5,1,7,1)),(83,(4,20,6,13)),(105,(5,21,8,7)),(126,(6,21,9,14))]:
    medido, archivo=auditar_corte(corte,esperado)
    assert medido==esperado and archivo.is_file()
for mal in [True,0,201,84.0]:
    try: auditar_corte(mal)
    except ValueError: pass
    else: raise AssertionError("Corte inválido aceptado")
print("QA A8.5 y tres variantes, aislamiento y contrato de plan: OK")\n'''))
            if args.direct:
                cwd = Path.cwd()
                try:
                    os.chdir(tmp)
                    espacio = {"__name__": "__main__"}
                    for cell in book.cells:
                        if cell.cell_type == "code":
                            exec(compile(cell.source, cell.id, "exec"), espacio)
                    print("OK ejecución por celdas en Python, sin Jupyter ni consulta viva.")
                finally:
                    os.chdir(cwd)
            else:
                executed = NotebookClient(book, timeout=90, kernel_name="python3",
                    resources={"metadata": {"path": tmp}}).execute()
                assert all(c.get("execution_count") is not None for c in executed.cells if c.cell_type == "code")
                assert not any(o.get("output_type") == "error" for c in executed.cells if c.cell_type == "code" for o in c.get("outputs", []))
                print("OK ejecución de núcleo guardado" if args.core else "OK ejecución completa del notebook guardado, sin consulta viva.")
        finally:
            if previous is None: os.environ.pop("TMPDIR", None)
            else: os.environ["TMPDIR"] = previous

if args.browser or args.browser_interaction:
    from playwright.sync_api import sync_playwright
    import shutil
    from functools import partial
    from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
    from threading import Thread

    class QuietHandler(SimpleHTTPRequestHandler):
        def log_message(self, *_args):
            pass

    server = ThreadingHTTPServer(('127.0.0.1', 0), partial(QuietHandler, directory=REV.parent))
    Thread(target=server.serve_forever, daemon=True).start()
    base_url = f'http://127.0.0.1:{server.server_port}/revision/'
    failures = []
    with sync_playwright() as p:
        chromium = os.environ.get("S01_CHROMIUM") or shutil.which("chromium") or shutil.which("google-chrome")
        browser = p.chromium.launch(executable_path=chromium, headless=True) if chromium else p.chromium.launch(headless=True)
        for width,height in [(1280,720),(1366,768),(1920,1080),(360,800)]:
            page=browser.new_page(viewport={"width":width,"height":height})
            errors=[]
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.set_default_timeout(5000)
            page.goto(base_url + "index.html")
            with page.expect_download() as cuaderno_descargado:
                page.get_by_role("link", name="Descargar cuaderno de esta versión").click()
            descarga = cuaderno_descargado.value
            assert descarga.suggested_filename == "s01-laboratorio.ipynb"
            assert descarga.path().read_bytes() == (REV / "s01-laboratorio.ipynb").read_bytes()
            page.locator('a[href="s01.html#portada"]').click()
            assert page.url.endswith("/s01.html#portada")
            assert page.locator("#cover").is_visible()
            assert page.locator("#cover svg[role=img]").count()==1
            if width>760:
                assert page.locator("#startClass").bounding_box()["y"]+page.locator("#startClass").bounding_box()["height"] <= page.locator("footer").bounding_box()["y"]
            page.locator("#startClass").click()
            assert page.locator("#lesson").is_visible()
            for i,s in enumerate(slides):
                page.locator("#jump").select_option(str(i))
                assert page.locator("#heading").inner_text()==s[2]
                assert page.locator("#experiment .diagram svg[role=img]").count()==1
                assert page.locator("#experiment .diagram figcaption").inner_text()==s[12]["visual"][1]
                actividad = page.locator("#experiment details.project-activity")
                resumen = actividad.locator("summary")
                esperado_abierto = width <= 760
                assert actividad.evaluate("e => e.open") == esperado_abierto
                if width > 760:
                    dimensiones = page.evaluate("""() => ({
                        h: document.documentElement.scrollHeight, v: innerHeight,
                        pie: document.querySelector("footer").getBoundingClientRect().top,
                        actividad: document.querySelector(".project-activity summary").getBoundingClientRect().bottom
                    })""")
                    if dimensiones["h"] > dimensiones["v"] + 2 or dimensiones["actividad"] > dimensiones["pie"] + 2:
                        failures.append({"viewport":[width,height],"slide":i+1,"projection":dimensiones})
                    resumen.focus()
                    page.keyboard.press("Enter")
                    assert actividad.evaluate("e => e.open")
                nested = page.locator("#experiment").evaluate("""e => [e, ...e.querySelectorAll(".tablewrap, pre")].filter(
                    el => el.scrollHeight > el.clientHeight + 2 && ["auto","scroll"].includes(getComputedStyle(el).overflowY)
                ).length""")
                if nested:
                    failures.append({"viewport":[width,height],"slide":i+1,"internal_scroll":nested})
                if page.evaluate("document.documentElement.scrollWidth > innerWidth+2"):
                    failures.append({"viewport":[width,height],"slide":i+1,"horizontal_overflow":True})
                if width > 760:
                    page.keyboard.press("Space")
                    assert not actividad.evaluate("e => e.open")
                if s[10] if len(s)>10 else False:
                    page.locator("#checkToggle").click()
                    select=page.locator("#quickCheck .checkpanel select")
                    assert select.input_value()==""
                    verify=page.locator(".checkpanel button")
                    assert verify.is_disabled()
                    select.select_option(str(s[10]["correct"]))
                    verify.click()
                    assert "Respuesta correcta" in page.locator(".checkpanel .feedback").inner_text()
                    page.locator("#checkToggle").click()
            indice = next(i for i, slide in enumerate(slides) if slide[6]=="challenge")
            page.locator("#jump").select_option(str(indice))
            reto = page.locator("#experiment")
            if width > 760:
                page.locator("#exploreToggle").click()
                assert reto.locator(".project-activity").evaluate("e => e.open")
            exportar = reto.get_by_role("button", name="Exportar planificación de A8")
            verificar = reto.get_by_role("button", name="Comprobar mis cuatro predicciones")
            assert not exportar.is_visible()
            verificar.click()
            assert "Completa los cuatro" in reto.inner_text()
            entradas = reto.locator(".output input[type=number]")
            for field, value in zip(entradas.all(), ("4","21","9","1")):
                field.fill(value)
            verificar.click()
            assert "3/4 predicciones compatibles" in reto.inner_text()
            assert "predijiste 4, resultado 5" in reto.inner_text()
            detalle = reto.locator(".project-activity")
            pestana = detalle.locator("summary")
            pestana.click()
            assert not detalle.evaluate("e => e.open")
            pestana.focus()
            page.keyboard.press("Enter")
            assert detalle.evaluate("e => e.open")
            assert entradas.nth(0).input_value() == "4"
            entradas.nth(0).fill("5")
            verificar.click()
            assert "4/4 predicciones compatibles" in reto.inner_text()
            with page.expect_download() as capturado:
                exportar.click()
            plan = read(Path(capturado.value.path()))
            assert capturado.value.suggested_filename=="s01-plan.json"
            assert plan["schema"]=="s01-plan-v1" and len(plan["cases"])==4
            base=plan["cases"][0]
            assert tuple(base[k] for k in ("N","L","C","pages","lastPage","blocks","lastBlock"))==(137,29,17,5,21,9,1)
            editor = reto.locator("form")
            numeros = editor.locator('input[type=number]')
            aplicar = reto.get_by_role("button", name="Aplicar caso")
            cancelar = reto.get_by_role("button", name="Volver al caso aplicado")
            assert not reto.locator('input[type=range]').count()
            assert aplicar.is_disabled()
            numeros.nth(0).fill("200")
            aplicar.click()
            assert numeros.nth(0).get_attribute("aria-invalid") == "true"
            assert "escribe un entero de 41 a 199" in editor.inner_text()
            assert entradas.nth(0).input_value() == "5"
            assert exportar.is_disabled()
            cancelar.click()
            assert numeros.nth(0).input_value() == "137"
            assert entradas.nth(0).input_value() == "5" and exportar.is_enabled()
            for field, value in zip(numeros.all(), ("84","21","14"), strict=True):
                field.fill(value)
            aplicar.focus()
            page.keyboard.press("Enter")
            assert entradas.nth(0).evaluate("e => e === document.activeElement")
            assert entradas.nth(0).input_value() == "" and not exportar.is_visible()
            for field, value in zip(entradas.all(), ("4","21","6","14"), strict=True):
                field.fill(value)
            verificar.click()
            assert "4/4 predicciones compatibles" in reto.inner_text()
            numeros.nth(0).fill("85")
            assert verificar.is_disabled() and exportar.is_disabled()
            cancelar.click()
            assert numeros.nth(0).input_value() == "84"
            assert [campo.input_value() for campo in entradas.all()] == ["4","21","6","14"]
            numeros.nth(0).fill("85")
            aplicar.click()
            assert all(campo.input_value() == "" for campo in entradas.all())
            assert not exportar.is_visible()
            reto.get_by_role("button",name="Ver ejemplo sin evaluar").click()
            with page.expect_download() as plan_nuevo_capturado:
                exportar.click()
            plan_nuevo = read(Path(plan_nuevo_capturado.value.path()))
            nuevo = plan_nuevo["cases"][0]
            assert tuple(nuevo[k] for k in ("N","L","C","pages","lastPage","blocks","lastBlock")) == (85,21,14,5,1,7,1)
            assert "no se registra un acierto" in reto.inner_text() and exportar.is_visible()
            page.locator("#routeToggle").click()
            with page.expect_download() as enlace_ruta:
                page.locator("#classRoute").get_by_role("link", name="Descargar cuaderno de esta versión").click()
            assert enlace_ruta.value.path().read_bytes() == (REV / "s01-laboratorio.ipynb").read_bytes()
            page.locator("#jump").select_option("22")
            variacion=page.locator("#experiment .controls select").first
            variacion.select_option("Intercambiar entidades")
            cotejo=page.locator(".cotejo-s01")
            assert "dos procesos" in cotejo.inner_text()
            assert cotejo.locator("strong").count()==2
            assert not page.evaluate("document.documentElement.scrollWidth > innerWidth+2")
            variacion.select_option("Invertir orden")
            assert "Se invirtió el orden" in cotejo.inner_text()
            assert not cotejo.locator("strong").count()
            variacion.select_option("Modificar entidad")
            assert cotejo.locator("strong").count()==1
            variacion.select_option("Sin cambio")
            assert "La copia coincide" in cotejo.inner_text()
            page.locator("#jump").select_option("24")
            panel=page.locator("#control159")
            assert panel.is_visible()
            for n, esperado in [(85,[5,1,7,1]),(83,[4,20,6,13]),(105,[5,21,8,7]),(126,[6,21,9,14])]:
                panel.locator("select").select_option(str(n))
                entradas=panel.locator("input")
                assert all(not e.input_value() for e in entradas.all())
                panel.locator("button").click()
                assert "Completa las cuatro" in panel.inner_text()
                for campo,x in zip(entradas.all(),esperado):
                    campo.fill(str(x))
                panel.locator("button").click()
                assert "4/4 predicciones" in panel.inner_text()
                entradas.first.fill("1")
                assert "4/4" not in panel.inner_text()
                panel.locator("button").click()
                assert "3/4 predicciones" in panel.inner_text()
                assert not page.evaluate("document.documentElement.scrollWidth > innerWidth+2")
            if errors: failures.extend({"viewport":[width,height],"error":e} for e in errors)
            page.close()
        browser.close()
    server.shutdown()
    server.server_close()
    if failures:
        print(json.dumps(failures,ensure_ascii=False,indent=2))
        raise SystemExit("QA visual no aprobada; resolver desbordamientos/errores antes de certificar.")
    print("OK navegador real: 26 pantallas en cuatro tamaños, sin scroll interno, A8 y descargas correctas. Falta ensayo humano.")
