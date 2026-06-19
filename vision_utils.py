import cv2
import numpy as np

def normalize_label(label):
    label = label.strip().upper()
    if label in ["ENIE", "ENE", "N~"]:
        return "Ñ"
    return label
#porque me complique con la ñ. si es igal a la n.
def extract_landmarks(hand_landmarks):
    points = []
    base_x = hand_landmarks.landmark[0].x
    base_y = hand_landmarks.landmark[0].y
    base_z = hand_landmarks.landmark[0].z
    for lm in hand_landmarks.landmark:
        points.extend([lm.x - base_x, lm.y - base_y, lm.z - base_z])
    return points

def draw_panel(frame, prediction, confidence, word, voice_enabled):
    cv2.rectangle(frame, (10, 10), (760, 130), (0, 0, 0), -1)
    cv2.putText(frame, f"Letra detectada: {prediction} | Confianza: {confidence:.2f}",
                (20, 45), cv2.FONT_HERSHEY_SIMPLEX, 0.85, (0, 255, 0), 2)
    cv2.putText(frame, f"Palabra: {word}", (20, 82),
                cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 255, 255), 2)
    voice = "ON" if voice_enabled else "OFF"
    cv2.putText(frame, f"Voz: {voice} | ESPACIO=agregar | ENTER=decir | B=borrar | R=reiniciar | S=evidencia | Q=salir",
                (20, 115), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)

def apply_canny(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    return cv2.Canny(blur, 80, 160)

def apply_harris(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray = np.float32(gray)
    dst = cv2.cornerHarris(gray, 2, 3, 0.04)
    dst = cv2.dilate(dst, None)
    result = frame.copy()
    if dst.max() > 0:
        result[dst > 0.01 * dst.max()] = [0, 0, 255]
    return result
