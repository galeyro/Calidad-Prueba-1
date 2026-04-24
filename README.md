# Sistema de Gestion de Clientes

Aplicacion web desarrollada en Python con Streamlit para cargar, validar y consultar un archivo CSV de clientes. El sistema permite buscar por ID, filtrar por ciudad, ordenar registros y obtener un resumen por ciudad, reutilizando los datos cargados en memoria durante la navegacion.

## Informacion tecnica

- Lenguaje: Python
- Framework principal: Streamlit
- Version de Python probada: `Python 3.14.2`
- Librerias utilizadas: `streamlit`, `pandas`, `pytest`
- Puerto de ejecucion configurado: `8080`

## Caracteristicas principales

- Carga del archivo `data/clientes.csv` desde la pagina principal.
- Validacion de la estructura del CSV antes de habilitar consultas.
- Omision de registros invalidos o incompletos.
- Exclusión de filas donde la columna `extra` contiene datos.
- Navegacion multipagina con Streamlit.
- Consultas sin recargar el archivo en cada pantalla.
- Pruebas automatizadas con `pytest`.

## Estructura del proyecto

```text
Calidad-Prueba1/
├── .streamlit/
│   └── config.toml
├── data/
│   └── clientes.csv
├── pages/
│   ├── 01_Consultar_Cliente_por_ID.py
│   ├── 02_Clientes_por_Ciudad.py
│   ├── 03_Clientes_Ordenados_por_Edad.py
│   ├── 04_Clientes_Ordenados_por_Nombre.py
│   └── 05_Resumen_por_Ciudad.py
├── tests/
│   ├── conftest.py
│   └── test_sistema.py
├── utils/
│   ├── gestor.py
│   └── lector_csv.py
├── Captura de pruebas y ejecución del proyecto/
├── app.py
└── README.md
```

## Requisitos para ejecutar

- Python `3.10` o superior
- `pip`
- Acceso a la terminal o consola del sistema

## Instalacion de dependencias

Desde la raiz del proyecto:

```powershell
pip install streamlit pandas pytest
```

Si en Windows `pip` no esta disponible directamente:

```powershell
py -m pip install streamlit pandas pytest
```

## Como ejecutar el sistema

La aplicacion ya esta configurada para ejecutarse en el puerto `8080` mediante [.streamlit/config.toml](/C:/Users/G_Laptop/Calidad-Prueba1/.streamlit/config.toml:1).

Ejecutar desde la raiz del proyecto:

```powershell
streamlit run app.py
```

Alternativa en Windows:

```powershell
py -m streamlit run app.py
```

Una vez iniciada la aplicacion, abrir en el navegador:

```text
http://localhost:8080
```

## Flujo general de uso

1. Ejecutar la aplicacion con `streamlit run app.py`.
2. La pagina principal carga por defecto el archivo `data/clientes.csv`.
3. El sistema muestra:
   - total de registros validos
   - total de registros omitidos
   - ruta activa del archivo
4. Si existen errores o advertencias, estos se presentan en pantalla.
5. Desde el menu lateral se puede navegar a:
   - Consultar Cliente por ID
   - Clientes por Ciudad
   - Clientes Ordenados por Edad
   - Clientes Ordenados por Nombre
   - Resumen por Ciudad

## Validaciones implementadas

Durante la carga del CSV, el sistema verifica:

- que el archivo exista
- que el archivo no este vacio
- que la estructura sea exactamente `id, nombre, email, ciudad, edad, extra`
- que `id`, `nombre`, `email`, `ciudad` y `edad` tengan datos
- que `id` y `edad` sean numericos
- que la columna `extra` no contenga valores

Los registros invalidos son descartados y el sistema informa la cantidad de omisiones junto con el detalle correspondiente.

## Funcionalidades disponibles

### Consultar cliente por ID

Permite buscar un cliente usando su identificador.

- Si el ID existe, se muestra el registro correspondiente.
- Si el ID no existe, se muestra `Cliente no encontrado.`

### Consultar clientes por ciudad

Permite filtrar clientes por ciudad.

- La busqueda normaliza valores como `quito` y `Quito`.
- Si no hay coincidencias, se muestra `No existen clientes en la ciudad ingresada.`

### Clientes ordenados por edad

Muestra los clientes de menor a mayor edad.

### Clientes ordenados por nombre

Muestra los clientes alfabeticamente por nombre.

### Resumen por ciudad

Muestra el conteo total de clientes por ciudad y destaca la ciudad con mayor cantidad de registros validos.

## Pruebas automatizadas

El proyecto incluye pruebas implementadas con `pytest` en [tests/test_sistema.py](/C:/Users/G_Laptop/Calidad-Prueba1/tests/test_sistema.py:1).

Casos cubiertos:

- busqueda de un cliente por ID valido
- busqueda de un ID inexistente
- filtro por ciudad usando `quito` y `Quito`
- verificacion del orden por edad
- validacion de exclusion de registros invalidos y ocultamiento de la columna `extra`

Para ejecutar las pruebas:

```powershell
pytest -v -s tests/test_sistema.py
```

La opcion `-v` muestra el nombre de cada prueba y `-s` permite visualizar los mensajes informativos impresos en consola.

## Evidencias de ejecucion y pruebas

El proyecto incluye la carpeta:

[Captura de pruebas y ejecución del proyecto](</C:/Users/G_Laptop/Calidad-Prueba1/Captura de pruebas y ejecución del proyecto>)

Esta carpeta contiene evidencias de:

- pantalla principal del sistema
- detalle de registros descartados
- busqueda por ID valido
- busqueda por ID inexistente
- filtro por ciudad con resultados
- filtro por ciudad sin coincidencias
- ordenamiento por edad
- ordenamiento por nombre
- resumen por ciudad
- salida de `pytest`
- medicion de tiempo de respuesta

Archivos incluidos:

- `01_Pantalla_Principal.png`
- `02_Detalle_Registros_Descartados.png`
- `03_Busqueda_ID_Valido.png`
- `04_Busqueda_ID_Inexistente.png`
- `05_Filtro_Ciudad_Quito.png`
- `06_Filtro_Ciudad_Sin_Coincidencias.png`
- `07_Ordenamiento_Por_Edad.png`
- `08_Ordenamiento_Por_Nombre.png`
- `09_Resumen_Por_Ciudad.png`
- `10_Resultados_Pytest.png`
- `11_Tiempo_De_Respuesta.png`

## Resultado de pruebas observado

Ejecucion registrada de pruebas automatizadas:

```text
5 passed
```

Tiempo de respuesta registrado para una busqueda por ID:

```text
0.435 ms
```

Este tiempo se encuentra por debajo del objetivo de `500 ms`.

## Contenido sugerido del paquete final

Para el archivo `.zip` final se recomienda incluir:

- `app.py`
- carpeta `pages/`
- carpeta `utils/`
- carpeta `tests/`
- carpeta `data/`
- carpeta `.streamlit/`
- carpeta `Captura de pruebas y ejecución del proyecto/`
- `README.md`

## Ejecutable

No se incluye ejecutable independiente, ya que el proyecto esta desarrollado en Python y se ejecuta directamente con Streamlit.

## Comandos utiles

Instalar dependencias:

```powershell
pip install streamlit pandas pytest
```

Ejecutar la aplicacion:

```powershell
streamlit run app.py
```

Ejecutar pruebas:

```powershell
pytest -v -s tests/test_sistema.py
```

## Notas finales

- El sistema espera encontrar el archivo principal en `data/clientes.csv`.
- La columna `extra` forma parte de la validacion del archivo, pero no debe mostrarse en la interfaz.
- Si se cambia la ruta del CSV, la recarga puede hacerse desde la barra lateral de la pagina principal.
- Se recomienda comprimir el proyecto con el nombre solicitado por la entrega, por ejemplo `Equipo_Nombre_Fase6.zip`.
# Calidad-Prueba-1
