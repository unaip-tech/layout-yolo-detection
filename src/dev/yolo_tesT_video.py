from ultralytics import YOLO
import cv2
import os

# Cargar modelo yolov8
model = YOLO('yolov8n.pt')

# Ruta del video origen y carpeta de salida
video_path = './video.mp4'
output_dir = './output'
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# Capturar video
cap = cv2.VideoCapture(video_path)
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = cap.get(cv2.CAP_PROP_FPS)

# Crear objeto VideoWriter
fourcc = cv2.VideoWriter_fourcc(*'mp4v')  # prueba también con 'XVID' y extensión .avi 
out_path = os.path.join(output_dir, 'video.mp4')
out = cv2.VideoWriter(out_path, fourcc, fps, (width, height))

if not out.isOpened():
    print("Error: No se pudo abrir el VideoWriter para grabar")
    cap.release()
    exit()

ret = True
while ret:
    ret, frame = cap.read()
    if ret:
        # Detectar y trackear objetos
        results = model.track(frame, persist=True)