from fastapi import FastAPI, Path, Body, Query

app = FastAPI()
app.title = 'Practico 2'

articulos = [
    {'id': 1, 'categoria': 'componentes', 'marca':'HyperX', 'articulo':'Mouse', 'precio':80000, 'activo': True},
    {'id': 2, 'categoria': 'componentes', 'marca':'HyperX', 'articulo':'Teclado','precio':120000, 'activo': True},
    {'id': 3, 'categoria': 'componentes', 'marca':'HyperX', 'articulo':'Auriculares','precio':160000, 'activo': True},
    {'id': 4, 'categoria': 'componentes', 'marca':'HyperX', 'articulo':'Microfono','precio':95000, 'activo': True},
    {'id': 5, 'categoria': 'componentes', 'marca':'HyperX', 'articulo':'Mouse Pad','precio':82000, 'activo': True},
    {'id': 6, 'categoria': 'insumos', 'marca':'Artic', 'articulo':'Pasta Termica','precio':30000, 'activo': True},
    {'id': 7, 'categoria': 'insumos', 'marca':'Generic', 'articulo':'Alcohol Isopropilico','precio':17000, 'activo': True},
    {'id': 8, 'categoria': 'conectividad', 'marca':'UPC', 'articulo':'Estabilizador','precio':12000, 'activo': True},
    {'id': 9, 'categoria': 'conectividad', 'marca':'TP-Link', 'articulo':'Placa De Wi-FI','precio':67000, 'activo': True},
    {'id': 10, 'categoria': 'conectividad', 'marca':'TP-Link', 'articulo':'Dongle Bluethoot','precio':30000, 'activo': True}
]

@app.get('/articulos')
async def get_articulo():
    return articulos

@app.get('/articulos/{id}')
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
    categoria: str = Body(min_length=1, max_length=50),
    marca: str = Body(min_length=1, max_length=50),
    articulo: str = Body(min_length=1, max_length=50),
    precio: float = Body(ge = 9000, lt= 1000000, description='Precio MAXIMO permitido $1.000.000')
):
    nuevo = {'id': id, 
             'categoria': categoria, 
             'marca': marca, 
             'articulo': articulo, 
             'precio': precio,
             'activo': True}
    articulos.append(nuevo)
    return {'detalle':'Articulo nuevo agreado'}

@app.delete('/articulos/{id}')
async def eliminar_articulo_by_id(
    id: int,
    logico: bool = Query(description='Desea mantener el registro?', default=False)
):
    for articulo in articulos:
        if articulo["id"] == id:
            if logico:
                articulo['activo'] = False
            else:
                articulos.remove(articulo)
            return {'detalle':'El articulo se ah borrado correctamente'}
    return {'detalle':'El articulo no se ha encontrado o no existe'}

@app.put('/articulo/{id}')
async def edit_articulo_by_id(
    id : int = Path(gt=0, description='Editar articulos por ID'),
    nombre_articulo: str = Body(max_length = 50),
    precio: int = Body(ge = 9000, lt=1000000),
    activo: bool = Body(description='Estado del articulo: True (Hay existencias) o False (No hay existencias)') #Para dar de baja un articulo de forma momentanea
):
    for articulo in articulos:
        if articulo['id'] == id:
            articulo['articulo'] = nombre_articulo
            articulo['precio'] = precio
            articulo['activo'] = activo
            return articulo
    return {'detalle':'El articulo no se ha encontrado o no existe'}