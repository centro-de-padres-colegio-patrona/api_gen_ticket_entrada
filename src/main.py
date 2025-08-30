from fastapi import FastAPI, Query
from fastapi.responses import StreamingResponse
from services.service_gen_ticket import gen_entrada

app = FastAPI()

@app.get("/generar_ticket")
def generar_ticket(
    familia: str,
    nombre_completo: str,
    colores: list[str] = Query(...),
    correlativo: int = Query(...),
    total: int = Query(...),
    num_listado: int = Query(...),
    curso: str = Query(...),
    jornada: str = Query(...),
    tipo: str = Query(...)
):
    print(familia, nombre_completo, colores, correlativo, total, num_listado, curso, jornada, tipo)
    img = gen_entrada(familia, nombre_completo, colores, correlativo, total, num_listado, curso, jornada, tipo)
    return StreamingResponse(img, media_type="image/png")
