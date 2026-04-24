from fastapi import FastAPI, Path, Body

app = FastAPI()
app.title = 'Practico 2'

articulos = [
    {'id': 1, 'categoria': 'componentes', 'marca':'HyperX', 'articulo':'Mouse', 'precio':80000},
    {'id': 2, 'categoria': 'componentes', 'marca':'HyperX', 'articulo':'Teclado','precio':120000},
    {'id': 3, 'categoria': 'componentes', 'marca':'HyperX', 'articulo':'Auriculares','precio':160000},
    {'id': 4, 'categoria': 'componentes', 'marca':'HyperX', 'articulo':'Microfono','precio':95000},
    {'id': 5, 'categoria': 'componentes', 'marca':'HyperX', 'articulo':'Mouse Pad','precio':82000},
    {'id': 6, 'categoria': 'insumos', 'marca':'Artic', 'articulo':'Pasta Termica','precio':30000},
    {'id': 7, 'categoria': 'insumos', 'marca':'Generic', 'articulo':'Alcohol Isopropilico','precio':17000},
    {'id': 8, 'categoria': 'conectividad', 'marca':'UPC', 'articulo':'Estabilizador','precio':12000},
    {'id': 9, 'categoria': 'conectividad', 'marca':'TP-Link', 'articulo':'Placa De Wi-FI','precio':67000},
    {'id': 10, 'categoria': 'conectividad', 'marca':'TP-Link', 'articulo':'Dongle Bluethoot','precio':30000}
]

@app.get('/articulos')
async def get_articulo():
    return articulos

@app.get('/articulos{id}')
async def get_articulo_by_id(
    id:int = Path(
        gt = 0,
        description='Buscar articulos por ID'
    )
):
    for articulo in articulos:
        if articulo['id'] == id:
            return articulo
    return {'detalle':'ID no encontrado'}

@app.post('/articulos')
async def post_articulo(
    id: int = Body(gt=0),
    categoria: str = Body(min_length=12, max_length=20),
    marca: str = Body(min_length=12, max_length=20),
    articulo: str = Body(min_length=12, max_length=50),
    precio: float = Body(ge = 9000, lt= 1000000)
):
    nuevo = {'id': id, 
             'categoria': categoria, 
             'marca': marca, 
             'articulo': articulo, 
             'precio': precio}
    articulos.append(nuevo)
    return {'detalle':'Articulo nuevo agreado'}

