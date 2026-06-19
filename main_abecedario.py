import os
import cv2
import joblib
import mediapipe as mp
import numpy as np
from datetime import datetime
from vision_utils import extract_landmarks, draw_panel, apply_canny, apply_harris
from voice_utils import SpanishSpeaker

MODEL_PATH = "models/modelo_senas.pkl"
ENCODER_PATH = "models/label_encoder.pkl"

def main():
    if not os.path.exists(MODEL_PATH) or not os.path.exists(ENCODER_PATH):
        print("No se encontró el modelo entrenado.")
        print("Ejecuta primero: py -3.12 train_model.py")
        return

    os.makedirs("evidencias", exist_ok=True)
    model = joblib.load(MODEL_PATH)
    encoder = joblib.load(ENCODER_PATH)
    speaker = SpanishSpeaker()
    word = ""

    mp_hands = mp.solutions.hands
    mp_draw = mp.solutions.drawing_utils
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("No se pudo abrir la cámara.")
        return

    with mp_hands.Hands(static_image_mode=False, max_num_hands=1,
                        min_detection_confidence=0.7, min_tracking_confidence=0.7) as hands:
        while True:
            ret, frame = cap.read()
            if not ret:
                break

            frame = cv2.flip(frame, 1)
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            result = hands.process(rgb)

            prediction = "Sin detectar"
            confidence = 0.0

            if result.multi_hand_landmarks:
                for hand_landmarks in result.multi_hand_landmarks:
                    mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
                    landmarks = extract_landmarks(hand_landmarks)
                    X = np.array(landmarks).reshape(1, -1)
                    probs = model.predict_proba(X)[0]
                    idx = np.argmax(probs)
                    prediction = encoder.inverse_transform([idx])[0]
                    confidence = probs[idx]
                    if confidence < 0.65:
                        prediction = "No seguro"

            draw_panel(frame, prediction, confidence, word, speaker.enabled)
            canny = apply_canny(frame)
            harris = apply_harris(frame)

            cv2.imshow("Traductor de abecedario", frame)
            cv2.imshow("Canny", canny)
            cv2.imshow("Harris", harris)

            key = cv2.waitKey(1) & 0xFF

            if key == ord("q"):
                break
            elif key == ord(" "):
                if prediction not in ["Sin detectar", "No seguro"]:
                    word += prediction
                    speaker.say(prediction)
                    print("Palabra:", word)
            elif key == 13:
                speaker.say(word)
                print("Diciendo palabra:", word)
            elif key == ord("b"):
                word = word[:-1]
                print("Palabra:", word)
            elif key == ord("r"):
                word = ""
                print("Palabra reiniciada.")
            elif key == ord("v"):
                speaker.toggle()
                print("Voz:", "activada" if speaker.enabled else "desactivada")
            elif key == ord("s"):
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                cv2.imwrite(f"evidencias/captura_{timestamp}.png", frame)
                cv2.imwrite(f"evidencias/canny_{timestamp}.png", canny)
                cv2.imwrite(f"evidencias/harris_{timestamp}.png", harris)
                print("Evidencia guardada.")

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
