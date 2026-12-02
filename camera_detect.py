import cv2
from ultralytics import YOLO

# โหลด YOLO model
model = YOLO("yolo11n.pt")

# เปิดกล้องของคอม
cap = cv2.VideoCapture(0)

if not cap.isOpened():
  print("ไม่สามารถเปิดกล้องได้")
  exit()

while True:
  ret, frame = cap.read()

  if not ret:
    print("อ่านภาพจากกล้องไม่ได้")
    break

  # ตรวจจับวัตถุ
  results = model(frame, verbose=False)

  # วาด Bounding Box
  output = results[0].plot()

  cv2.imshow("Elevator Object Detection", output)

  # กด q เพื่อปิด
  if cv2.waitKey(1) & 0xFF == ord("q"):
    break

cap.release()
cv2.destroyAllWindows()
