#!/bin/bash
echo -e "\e[1;32m[*] Instalando dependencias necesarias...\e[0m"
pkg install php python git -y

echo -e "\e[1;32m[*] Instalando librerías de Python...\e[0m"
pip install colorama

echo -e "\e[1;34m[+] Todo está listo. Ejecuta 'python thebest.py'\e[0m"