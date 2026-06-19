# Traductor de Lengua de Señas - Solo Abecedario

Reconoce solo letras: A-Z incluyendo Ñ. Forma palabras y las dice con voz en español.

## Instalar
py -3.12 -m pip install -r requirements.txt

## Capturar
py -3.12 menu_abecedario.py

O por letra:
py -3.12 collect_data.py A
py -3.12 collect_data.py B
py -3.12 collect_data.py ENIE

## Entrenar
py -3.12 train_model.py

## Ejecutar
py -3.12 main_abecedario.py

Controles:
ESPACIO = agregar letra
ENTER = decir palabra
B = borrar
R = reiniciar
V = activar/desactivar voz
S = guardar evidencia
Q = salir
