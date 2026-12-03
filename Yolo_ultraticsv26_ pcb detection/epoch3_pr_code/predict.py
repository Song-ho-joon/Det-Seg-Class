from pathlib import Path
from ultralytics import YOLO


weight_path = Path("runs/detect/runs/deeppcb/first_train/weights/best.pt")

image_dir = Path("deeppcb_yolo/images/val")

if not weight_path.is_file():
    raise FileNotFoundError(weight_path)

if not image_dir.is_dir():
    raise FileNotFoundError(image_dir)


#Fine-tuning된 YOLO 모델 불렁괴
model = YOLO(str(weight_path))

#PCB 결함 추론
results = model.predict(
    source = str(image_dir),
    imgsz = 640,
    conf = 0.25, # 이 값보다 낮은 예측은 제외
    device = 0,
    save = True,
    project = "runs/deeppcb",
    name = "first_predict"
)

print(results)



# 예측 결과 출력
for result in results:
    print("Image:", result.path)
    print("Detected boxes:", len(result.boxes))


