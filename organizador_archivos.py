import os
import shutil
import json
from datetime import datetime

def mostrar_banner():
    banner = r"""
  /$$$$$$                                          /$$                           /$$                    
 /$$__  $$                                        |__/                          | $$                    
| $$  \ $$  /$$$$$$   /$$$$$$   /$$$$$$  /$$$$$$$  /$$ /$$$$$$$$  /$$$$$$   /$$$$$$$  /$$$$$$   /$$$$$$ 
| $$  | $$ /$$__  $$ /$$__  $$ |____  $$| $$__  $$| $$|____ /$$/ |____  $$ /$$__  $$ /$$__  $$ /$$__  $$
| $$  | $$| $$  \__/| $$  \ $$  /$$$$$$$| $$  \ $$| $$   /$$$$/   /$$$$$$$| $$  | $$| $$  \ $$| $$  \__/
| $$  | $$| $$      | $$  | $$ /$$__  $$| $$  | $$| $$  /$$__/   /$$__  $$| $$  | $$| $$  | $$| $$      
|  $$$$$$/| $$      |  $$$$$$$|  $$$$$$$| $$  | $$| $$ /$$$$$$$$|  $$$$$$$|  $$$$$$$|  $$$$$$/| $$      
 \______/ |__/       \____  $$ \_______/|__/  |__/|__/|________/ \_______/ \_______/ \______/ |__/      
                     /$$  \ $$                                                                          
                    |  $$$$$$/                                                                          
                     \______/                                                                           
       /$$                 /$$$$$$$$                    /$$                                             
      | $$                |__  $$__/                   | $$                                             
  /$$$$$$$  /$$$$$$          | $$  /$$$$$$  /$$   /$$ /$$$$$$    /$$$$$$   /$$$$$$$                     
 /$$__  $$ /$$__  $$         | $$ /$$__  $$|  $$ /$$/|_  $$_/   /$$__  $$ /$$_____/                     
| $$  | $$| $$$$$$$$         | $$| $$$$$$$$ \  $$$$/   | $$    | $$  \ $$|  $$$$$$                      
| $$  | $$| $$_____/         | $$| $$_____/  >$$  $$   | $$ /$$| $$  | $$ \____  $$                     
|  $$$$$$$|  $$$$$$$         | $$|  $$$$$$$ /$$/\  $$  |  $$$$/|  $$$$$$/ /$$$$$$$/                     
 \_______/ \_______/         |__/ \_______/|__/  \__/   \___/   \______/ |_______/                      
                                                                                                        
"""
    print(banner)
    print("=" * 90)
    print(" Sistema Automático de Organización de Archivos v1.0".center(90))
    print("=" * 90)
    print()

def cargar_extensiones():
    try:
        with open('extensiones.json', 'r', encoding='utf-8') as f:
            categorias = json.load(f)
        
        extensiones_dict = {}
        for carpeta, extensiones in categorias.items():
            for ext in extensiones:
                extensiones_dict[ext] = carpeta
        
        return extensiones_dict
    except FileNotFoundError:
        print('[!] Error: No se encontró el archivo extensiones.json')
        return {}
    except json.JSONDecodeError:
        print('[!] Error: El archivo extensiones.json está mal formateado')
        return {}

archivos_procesados = []

def escribir_log(mensaje):
    with open('log_organizador.txt', 'a', encoding='utf-8') as log:
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        log.write(f'[{timestamp}] {mensaje}\n')

def mostrar_menu():
    print('\n' + '=' * 90)
    print(' MENU '.center(90, '='))
    print('=' * 90)
    print('\n  1. Organizar carpeta actual')
    print('  2. Organizar otra carpeta')
    print('  3. Ver extensiones soportadas')
    print('  4. Salir')
    print('\n' + '-' * 90)

def mostrar_extensiones(extensiones_carpetas):
    print('\n' + '=' * 90)
    print(' EXTENSIONES SOPORTADAS '.center(90, '='))
    print('=' * 90 + '\n')
    
    carpetas_dict = {}
    for ext, carpeta in extensiones_carpetas.items():
        if carpeta not in carpetas_dict:
            carpetas_dict[carpeta] = []
        carpetas_dict[carpeta].append(ext)
    
    for carpeta, extensiones in sorted(carpetas_dict.items()):
        print(f'  {carpeta}:')
        print(f'    {", ".join(sorted(extensiones))}')
        print()
    
    total = len(extensiones_carpetas)
    print(f'  Total: {total} extensiones soportadas')
    print('=' * 90)

def organizar_archivos(ruta_origen, extensiones_carpetas):
    archivos_procesados.clear()
    
    print('\n[*] Iniciando proceso de organización...')
    print(f'[*] Ruta: {os.path.abspath(ruta_origen)}\n')
    escribir_log(f'Inicio de organización en: {ruta_origen}')
    
    if not os.path.exists(ruta_origen):
        print(f'  [!] Error: La ruta no existe')
        escribir_log(f'Error: Ruta no existe - {ruta_origen}')
        input('\n  Presiona ENTER para continuar...')
        return
    
    try:
        archivos = [f for f in os.listdir(ruta_origen) if os.path.isfile(os.path.join(ruta_origen, f))]
    except Exception as e:
        print(f'  [!] Error al leer la carpeta: {e}')
        escribir_log(f'Error al leer carpeta: {e}')
        input('\n  Presiona ENTER para continuar...')
        return
    
    print(f'[i] Archivos encontrados: {len(archivos)}\n')
    print('-' * 90)
    
    for archivo in archivos:
        if archivo in ['organizador_archivos.py', 'log_organizador.txt', 'extensiones.json']:
            continue
        
        _, extension = os.path.splitext(archivo)
        extension = extension.lower()
        
        if extension in extensiones_carpetas:
            carpeta_destino = extensiones_carpetas[extension]
            
            ruta_carpeta = os.path.join(ruta_origen, carpeta_destino)
            if not os.path.exists(ruta_carpeta):
                os.makedirs(ruta_carpeta)
                print(f'  [+] Carpeta creada: {carpeta_destino}')
                escribir_log(f'Carpeta creada: {carpeta_destino}')
            
            origen = os.path.join(ruta_origen, archivo)
            destino = os.path.join(ruta_carpeta, archivo)
            
            try:
                shutil.move(origen, destino)
                print(f'  [OK] {archivo} -> {carpeta_destino}/')
                escribir_log(f'Movido: {archivo} -> {carpeta_destino}/')
                archivos_procesados.append(archivo)
            except Exception as e:
                print(f'  [!] Error al mover {archivo}: {e}')
                escribir_log(f'Error al mover {archivo}: {e}')
        else:
            print(f'  [~] {archivo} (extensión no reconocida)')
            escribir_log(f'Ignorado: {archivo} - extensión {extension}')
    
    print('\n' + '=' * 90)
    print(' RESUMEN '.center(90, '='))
    print('=' * 90)
    print(f'\n  Archivos procesados: {len(archivos_procesados)}')
    escribir_log(f'Completado. Archivos procesados: {len(archivos_procesados)}')
    
    if archivos_procesados:
        print(f'\n  Archivos organizados:')
        for archivo in archivos_procesados:
            print(f'    • {archivo}')
    
    print(f'\n  [i] Log: log_organizador.txt')
    print('\n' + '=' * 90)
    print(' ¡Completado! '.center(90, '='))
    print('=' * 90)
    
    input('\n  Presiona ENTER para continuar...')

def main():
    mostrar_banner()
    
    extensiones_carpetas = cargar_extensiones()
    if not extensiones_carpetas:
        print('\n[!] No se pudieron cargar las extensiones. Verifica extensiones.json')
        input('\nPresiona ENTER para salir...')
        return
    
    print(f'[i] {len(extensiones_carpetas)} extensiones cargadas correctamente\n')
    
    while True:
        mostrar_menu()
        
        try:
            opcion = input('\n  Opción [1-4]: ').strip()
            
            if opcion == '1':
                confirmar = input('\n  ¿Organizar carpeta actual? (S/N): ').strip().upper()
                if confirmar in ['S', 'SI']:
                    organizar_archivos('.', extensiones_carpetas)
                else:
                    print('\n  [i] Operación cancelada.')
                    input('\n  Presiona ENTER para continuar...')
            
            elif opcion == '2':
                print('\n' + '-' * 90)
                ruta = input('  Ruta de la carpeta: ').strip()
                if ruta:
                    confirmar = input(f'\n  ¿Organizar "{ruta}"? (S/N): ').strip().upper()
                    if confirmar in ['S', 'SI']:
                        organizar_archivos(ruta, extensiones_carpetas)
                    else:
                        print('\n  [i] Operación cancelada.')
                        input('\n  Presiona ENTER para continuar...')
                else:
                    print('\n  [!] No se ingresó ninguna ruta.')
                    input('\n  Presiona ENTER para continuar...')
            
            elif opcion == '3':
                mostrar_extensiones(extensiones_carpetas)
                input('\n  Presiona ENTER para continuar...')
            
            elif opcion == '4':
                print('\n' + '=' * 90)
                print(' SALIENDO '.center(90, '='))
                print('=' * 90)
                print('\n  ¡Hasta luego!\n')
                break
            
            else:
                print('\n  [!] Opción no válida.')
                input('\n  Presiona ENTER para continuar...')
        
        except KeyboardInterrupt:
            print('\n\n  [i] Programa interrumpido.')
            print('\n  ¡Hasta luego!\n')
            break
        except Exception as e:
            print(f'\n  [!] Error: {e}')
            input('\n  Presiona ENTER para continuar...')

if __name__ == '__main__':
    main()
