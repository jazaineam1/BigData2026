"""Ejecuta S01 en un kernel IPython en el mismo proceso, sin conexión de Jupyter por red."""
from contextlib import chdir
from pathlib import Path
import tempfile
import nbformat
from ipykernel.inprocess.manager import InProcessKernelManager

root = Path(__file__).resolve().parents[1]
book = nbformat.read(root / "revision/s01-laboratorio.ipynb", as_version=4)
nbformat.validate(book)
manager = InProcessKernelManager()
manager.start_kernel()
shell = manager.kernel.shell
total = 0
try:
    with tempfile.TemporaryDirectory() as folder, chdir(folder):
        for cell in book.cells:
            if cell.cell_type == "code":
                print(cell.id, flush=True)
                result = shell.run_cell(cell.source, store_history=True)
                result.raise_error()
                total += 1
        assert shell.user_ns["revision_a7"]["Pares ID y entidad"] is False
        assert shell.user_ns["resultado_corte"] == (5, 1, 7, 1)
        assert shell.user_ns["verificar_zip_entrega"](shell.user_ns["ruta_evidencia"])["modo"] == "guiado"
finally:
    # En ipykernel 7.4 el cierre puede detener el bucle antes de terminar su limpieza.
    # Esperar la cancelación solo si el gestor usa esa tarea auxiliar.
    import asyncio
    hilo = manager.kernel.iopub_thread
    tarea = getattr(hilo, "_event_pipe_gc_task", None)
    try:
        if tarea is not None and not tarea.done() and tarea.get_loop().is_running():
            async def cerrar():
                tarea.cancel()
                await asyncio.gather(tarea, return_exceptions=True)
            asyncio.run_coroutine_threadsafe(cerrar(), tarea.get_loop()).result(timeout=5)
    finally:
        manager.shutdown_kernel()
print(f"OK · {total} celdas de código en el kernel local en proceso.")
