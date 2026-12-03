from pathlib import Path
from ultralytics import YOLO


data_path = Path("deeppcb_yolo/data.yaml").resolve()

if not data_path.is_file():
    raise FileNotFoundError(data_path)


model = YOLO("yolo26n.pt")


results = model.train(
    data = str(data_path),
    epochs = 3,
    imgsz = 640,
    batch = 4,
    device = 0,
    workers = 2,
    project = "runs/deeppcb",
    name= "first_train"
)


print("Training Finished")
print("Results : ", model.trainer.save_dir)


