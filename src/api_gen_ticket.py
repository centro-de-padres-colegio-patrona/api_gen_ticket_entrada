from fastapi import FastAPI, Query
from fastapi.responses import StreamingResponse
from io import BytesIO
from PIL import Image, ImageDraw, ImageFont
import qrcode
import os

app = FastAPI()

def gen_entrada(familia, nombre_completo, colores, correlativo, total, num_listado, curso, jornada, tipo):
    color_text = "/".join(colores)
    serial = f"{correlativo}/{total}"
    background_file = 'fondo_entrada.png'
    qr_data = f"https://registro-patrona.onrender.com/api/entrada_qr?familia={familia}&jornada={jornada}&tipo={tipo}&correlativo={correlativo}"

    textos_map = [
        {'size': 30, 'texto': familia, 'x': 190, 'y': 385},
        {'size': 30, 'texto': nombre_completo, 'x': 58, 'y': 415},
        {'size': 30, 'texto': 'Bloques: ' + color_text, 'x': 58, 'y': 445},
        {'size': 30, 'texto': 'Jornada: ' + jornada, 'x': 58, 'y': 475},
        {'size': 30, 'texto': serial, 'x': 375, 'y': 615},
        {'size': 30, 'texto': f"Curso: {curso}", 'x': 350, 'y': 655},
        {'size': 30, 'texto': f"Nro List: {num_listado}", 'x': 350, 'y': 690},
    ]
    textos_centrados_horizontal_map = [
        {'size': 50, 'texto': tipo, 'y': 104}
    ]

    fondo = Image.open(os.path.join('img', background_file)).convert("RGBA")
    draw = ImageDraw.Draw(fondo)

    def cargar_fuente(size):
        try:
            return ImageFont.truetype("/usr/share/fonts/truetype/teluguvijayam/PottiSreeramulu.ttf", size=size)
        except IOError:
            return ImageFont.load_default()

    for texto_data in textos_map:
        fuente = cargar_fuente(texto_data['size'])
        draw.text((texto_data['x'], texto_data['y']), texto_data['texto'], font=fuente, fill="black")

    for texto_data in textos_centrados_horizontal_map:
        fuente = cargar_fuente(texto_data['size'])
        w_sup, _ = draw.textsize(texto_data['texto'], font=fuente)
        x_sup = (fondo.size[0] - w_sup) // 2
        draw.text((x_sup, texto_data['y']), texto_data['texto'], font=fuente, fill="white")

    qr = qrcode.make(qr_data).resize((215, 215)).convert("RGBA")
    fondo.paste(qr, (45, 528), qr)

    img_io = BytesIO()
    fondo.save(img_io, format='PNG')
    img_io.seek(0)
    return img_io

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
    img = gen_entrada(familia, nombre_completo, colores, correlativo, total, num_listado, curso, jornada, tipo)
    return StreamingResponse(img, media_type="image/png")
