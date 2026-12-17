"""Pruebas con cantidades ficticias. No genera registros de clase."""
import json,os,shutil
from pathlib import Path
from playwright.sync_api import sync_playwright

root=Path(__file__).resolve().parents[1]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv('S01_CHROMIUM') or shutil.which('chromium'))
    for w,h in [(360,800),(1280,720)]:
        p=b.new_page(viewport={'width':w,'height':h})
        p.set_default_timeout(3000)
        p.goto((root/'docs/S01_piloto_159.html').as_uri())
        put=lambda key,x:p.locator(f'[id="{key}"]').fill(str(x))
        boton=p.locator('#guardar')
        assert boton.is_disabled()
        put('grupo',11)
        put('0ini',0)
        assert "No aplica" in p.locator('#r0').inner_text()
        for k,v in {'0ini':11,'0ok':9,'0acceso':2,'1ini':11,'1h0':8,'1h1':2,'1h2':1,'1acceso':1,'2ini':9,'2ok':7,'2def':10,'2sust':9}.items():
            put(k,v)
        assert p.get_by_text("Meta alcanzada").count()==2
        put('1h2',2)
        assert boton.is_disabled()
        put('1h2',1)
        put('1h0',7)
        assert "Meta pendiente" in p.locator('#r1').inner_text()
        put('1h0',8)
        for i,t in enumerate(p.locator('tbody tr').all()):
            a,z=t.locator('td').nth(1).inner_text().split('–')
            put('a'+str(i),a)
            put('b'+str(i),z)
        assert "Fin al minuto 159" in p.locator('#duracion').inner_text()
        put('a2',35)
        assert boton.is_disabled()
        put('a2',48)
        assert p.evaluate("document.documentElement.scrollWidth<=innerWidth+1")
        with p.expect_download() as d: boton.click()
        doc=json.loads(d.value.path().read_text())
        assert doc['registro_completo'] and doc['plan_minutos']==159
        assert [x['meta_lograda'] for x in doc['observaciones']]==[True,True,None]
        p.close()
    b.close()
print('OK piloto S01. Dos tamaños, datos simulados, tiempos y JSON.')
