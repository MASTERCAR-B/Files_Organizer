# Organizador de Archivos por Tipo

## Descripción
Este programa organiza automáticamente los archivos de una carpeta en subcarpetas según su tipo de extensión. 
Cuenta con una interfaz interactiva de terminal con menú de opciones.

## Archivos del Proyecto

### `organizador_archivos.py`
Programa principal con la lógica de organización.

### `extensiones.json`
Archivo de configuración con todas las extensiones soportadas (120+).
Puedes editarlo fácilmente para agregar o quitar extensiones.

### `log_organizador.txt`
Se crea automáticamente para registrar todas las operaciones.

## Componentes del Código

### 1. Carga de Extensiones desde JSON
```python
def cargar_extensiones():
    with open('extensiones.json', 'r') as f:
        categorias = json.load(f)
    # Convierte el JSON en diccionario de extensiones
```

### 2. Función Principal: `organizar_archivos()`
Mueve automáticamente los archivos a sus carpetas correspondientes.

### 3. Lista de Archivos Procesados
Variable `archivos_procesados` que guarda todos los archivos que fueron movidos.

### 4. Log de Operaciones
Se crea el archivo `log_organizador.txt` con registro de todas las operaciones realizadas.

## Cómo Usar

1. Ejecuta el programa:
   ```
   python organizador_archivos.py
   ```

2. Se mostrará un menú con opciones:
   ```
   1. Organizar carpeta actual
   2. Organizar otra carpeta (especificar ruta)
   3. Ver extensiones soportadas
   4. Salir
   ```

3. Selecciona la opción que desees:
   - **Opción 1**: Organiza los archivos de la carpeta donde está el programa
   - **Opción 2**: Te permite ingresar la ruta de cualquier carpeta para organizar
   - **Opción 3**: Muestra todas las extensiones soportadas
   - **Opción 4**: Cierra el programa

4. El programa te pedirá confirmación antes de organizar
5. Los archivos se organizarán en carpetas según su extensión
6. Revisa el archivo `log_organizador.txt` para ver el registro de operaciones

## Características Especiales

- **Banner ASCII**: Diseño profesional al inicio del programa
- **Configuración JSON**: Extensiones separadas en archivo JSON para fácil edición
- **Menú Simplificado**: Interfaz limpia y directa
- **Confirmación de Operaciones**: Pide confirmación antes de mover archivos
- **Mensajes Informativos**: Iconos para diferenciar éxitos, errores e información
- **Log Detallado**: Registro completo de todas las operaciones
- **120+ Extensiones**: Soporta la mayoría de tipos de archivos comunes

## Ejemplo de Uso

```
  Selecciona una opción [1-4]: 2
  
  Ingresa la ruta de la carpeta a organizar: C:\Users\Usuario\Descargas
  
  ¿Organizar la carpeta "C:\Users\Usuario\Descargas"? (S/N): S
  
  [*] Iniciando proceso de organización...
  [*] Ruta a organizar: C:\Users\Usuario\Descargas
  
  [i] Archivos encontrados: 25
  
  [+] Nueva carpeta creada: Documentos
  [OK] reporte.pdf -> Documentos/
  [OK] tarea.docx -> Documentos/
  [+] Nueva carpeta creada: Imagenes
  [OK] foto1.jpg -> Imagenes/
  [OK] screenshot.png -> Imagenes/
```

## Ejemplo de Resultado

Antes:
```
carpeta/
├── documento.pdf
├── foto.jpg
├── cancion.mp3
├── video.mp4
└── organizador_archivos.py
```

Después:
```
carpeta/
├── Documentos/
│   └── documento.pdf
├── Imagenes/
│   └── foto.jpg
├── Musica/
│   └── cancion.mp3
├── Videos/
│   └── video.mp4
├── organizador_archivos.py
└── log_organizador.txt
```

## Notas
- El programa NO mueve sus propios archivos (organizador_archivos.py, extensiones.json, log)
- Si una extensión no está en el JSON, el archivo se ignora
- Para agregar extensiones, edita el archivo `extensiones.json`
- El JSON está organizado por categorías para fácil lectura

