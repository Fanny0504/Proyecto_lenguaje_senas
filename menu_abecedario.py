import subprocess
import sys

CLASES = ["A","B","C","D","E","F","G","H","I","J","K","L","M","N","ENIE","O","P","Q","R","S","T","U","V","W","X","Y","Z"]

def main():
    while True:
        print("\n=== MENÚ DE CAPTURA DEL ABECEDARIO ===")
        for i, clase in enumerate(CLASES, start=1):
            print(f"{i}. {'Ñ' if clase == 'ENIE' else clase}")
        print("0. Salir")

        opcion = input("Elige la letra: ").strip()
        if opcion == "0":
            break
        if not opcion.isdigit():
            print("Opción inválida.")
            continue

        idx = int(opcion) - 1
        if idx < 0 or idx >= len(CLASES):
            print("Opción inválida.")
            continue

        subprocess.run([sys.executable, "collect_data.py", CLASES[idx]])

if __name__ == "__main__":
    main()
    #esto si me facilito, para el entrenamiento .
