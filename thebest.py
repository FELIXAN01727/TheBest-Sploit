import os
import sys
import subprocess
import shutil
from colorama import Fore, Style, init

init(autoreset=True)

def banner():
    os.system('clear' if os.name == 'posix' else 'cls')
    print(Fore.CYAN + "===============================================")
    print(Fore.GREEN + "          THEBEST SPLOIT - WINDOWS TO TERMUX   ")
    print(Fore.CYAN + "===============================================")

def main():
    banner()
    foto_ruta = input(Fore.YELLOW + "Ruta de la foto (ej en Termux: /sdcard/Download/foto.jpg): ")
    titulo = input(Fore.YELLOW + "Título de la publicación: ")
    resumen = input(Fore.YELLOW + "Mini resumen/descripción: ")
    url_accion = input(Fore.YELLOW + "URL de redirección (ej: https://facebook.com): ")

    if not os.path.exists(foto_ruta):
        print(Fore.RED + "[-] Error: La foto indicada no existe en esa ruta.")
        sys.exit()

    print(Fore.BLUE + "\n[*] Configurando plantilla...")
    extension = os.path.splitext(foto_ruta)[1]
    foto_destino = f"templates/preview{extension}"
    shutil.copyfile(foto_ruta, foto_destino)

    with open("templates/index.php", "r") as file:
        contenido = file.read()

    contenido = contenido.replace("{{TITULO}}", titulo)
    contenido = contenido.replace("{{RESUMEN}}", resumen)
    contenido = contenido.replace("{{IMAGEN}}", f"preview{extension}")
    contenido = contenido.replace("{{REDIRECCION}}", url_accion)

    with open("templates/index.html", "w") as file:
        file.write(contenido)

    print(Fore.GREEN + "[+] Configuración de plantilla exitosa.")
    print(Fore.MAGENTA + "\n[*] Encendiendo servidor local en http://127.0.0.1:8080")
    print(Fore.RED + "[!] Presiona CTRL + C para apagar el servidor.")

    try:
        subprocess.run(["php", "-S", "127.0.0.1:8080", "-t", "templates/"])
    except KeyboardInterrupt:
        print(Fore.RED + "\n[-] Deteniendo servidores...")
    finally:
        if os.path.exists("templates/index.html"):
            os.remove("templates/index.html")
        if os.path.exists(foto_destino):
            os.remove(foto_destino)

if __name__ == "__main__":
    main()