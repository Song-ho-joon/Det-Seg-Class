from pathlib import Path 
from ultralytics import YOLO


weight_path = Path("runs/detect/runs/deeppcb/first_train/weights/best.pt")


if not weight_path.is_file():
    raise FileNotFoundError(weight_path)



model = YOLO(str(weight_path))

#onnx 변환
onnx_path = model.export(
    format = "onnx",
    imgsz = 640,
    dynamic = False,
    simplify = True
)

print("ONNX Export 완료")
print("저장 경로:", onnx_path)

