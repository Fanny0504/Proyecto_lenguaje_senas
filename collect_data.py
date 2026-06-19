import os
import csv
import sys
import cv2
import mediapipe as mp # pyright: ignore[reportMissingImports]
from vision_utils import extract_landmarks, normalize_label

DATA_PATH = "data/senas_dataset.csv"
VALID_LABELS = list("ABCDEFGHIJKLMN") + ["Ñ"] + list("OPQRSTUVWXYZ")

def main():
    if len(sys.argv) < 2:
        print("Uso: py -3.12 collect_data.py LETRA")
        print("Para Ñ usa: py -3.12 collect_data.py ENIE")
        return

    label = normalize_label(sys.argv[1])

    if label not in VALID_LABELS:
        print("Etiqueta no válida. Solo se aceptan letras del abecedario.")
        return

    os.makedirs("data", exist_ok=True)
    file_exists = os.path.exists(DATA_PATH)

    mp_hands = mp.solutions.hands
    mp_draw = mp.solutions.drawing_utils
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("No se pudo abrir la cámara.")
        return

    with mp_hands.Hands(static_image_mode=False, max_num_hands=1,
                        min_detection_confidence=0.7, min_tracking_confidence=0.7) as hands:
        print(f"Capturando letra: {label}")
        print("C = guardar muestra | Q = salir")
        count = 0

        with open(DATA_PATH, mode="a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            if not file_exists:
                writer.writerow(["label"] + [f"p{i}" for i in range(63)])

            while True:
                ret, frame = cap.read()
                if not ret:
                    break

                frame = cv2.flip(frame, 1)
                rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                result = hands.process(rgb)
                landmarks = None

                if result.multi_hand_landmarks:
                    for hand_landmarks in result.multi_hand_landmarks:
                        mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
                        landmarks = extract_landmarks(hand_landmarks)

                cv2.rectangle(frame, (10, 10), (700, 90), (0, 0, 0), -1)
                cv2.putText(frame, f"Letra: {label} | Muestras: {count}", (20, 45),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
                cv2.putText(frame, "C=guardar muestra | Q=salir", (20, 78),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

                cv2.imshow("Captura de abecedario", frame)
                key = cv2.waitKey(1) & 0xFF

                if key == ord("c"):
                    if landmarks is not None:
                        writer.writerow([label] + landmarks)
                        count += 1
                        print(f"Muestra {count} guardada para {label}")
                    else:
                        print("No se detectó mano.")
                elif key == ord("q"):
                    break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
