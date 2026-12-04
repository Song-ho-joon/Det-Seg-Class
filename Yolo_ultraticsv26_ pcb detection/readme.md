# YOLO26 Ultralytics 사용 - 간단 PCB Detection

> **Note:** 본 저장소는 개인 학습 및 포트폴리오 목적으로 작성되었습니다.  
> 사용된 `ultralytics` 라이브러리는 AGPL-3.0 라이선스를 따르며, 비상업적 연구/학습 용도로만 활용합니다.

| 항목 | 내용 |
| :--- | :--- |
| **OS** | Ubuntu Linux |
| **환경** | Conda `mini_detection` |
| **PyTorch** | `2.5.1+cu121` (기존 확인) |
| **모델** | Ultralytics YOLO26n Detection |
| **사전학습 가중치** | `yolo26n.pt` |
| **데이터셋** | DeepPCB (PCB 결함 6종) |
| **출력** | `best.pt`, 예측 이미지, 평가 지표, ONNX |

---

## 환경설정

### 1. Conda 가상환경 생성 및 활성화
```bash
conda create -n mini_detection python=3.10 -y
conda activate mini_detection
```

### 2. PyTorch 및 CUDA 확인
```bash
python -c "import torch; print(torch.__version__); print(torch.cuda.is_available())"
```

### 3. Ultralytics 설치
```bash
python -m pip install ultralytics
```

---

## 프로젝트 폴더 구조

최상위 프로젝트 경로: `/home/hojoon/Documents/pcb_project`

```text
pcb_project/
├── data/
│   ├── raw/
│   │   └── DeepPCB/
│   └── processed/
├── configs/
├── scripts/
├── src/
├── runs/
├── results/
├── exports/
├── README.md
└── .gitignore
```

| 폴더 | 역할 |
| :--- | :--- |
| `data/raw` | DeepPCB 원본 데이터 |
| `data/processed` | YOLO 형식으로 변환한 데이터 |
| `configs` | 데이터셋 및 학습 설정 파일 |
| `scripts` | 전처리, 학습, 평가, 추론 실행 코드 |
| `src` | 직접 구현한 재사용 함수 및 클래스 |
| `runs` | 학습 결과, `best.pt`, `last.pt` |
| `results` | 공식 Test 평가 및 성능 비교 결과 |
| `exports` | ONNX 등 배포용 모델 |

### 폴더 생성 명령어
```bash
mkdir -p data/raw data/processed
mkdir -p configs scripts src
mkdir -p runs results exports

touch README.md .gitignore
```

### 생성 결과 확인
```bash
ls -la
```

---

## 데이터셋 준비

- **출처:** [https://github.com/tangsanli5201/DeepPCB](https://github.com/tangsanli5201/DeepPCB)

### 1. DeepPCB 원본 다운로드
용량과 시간을 줄이기 위해 `--depth 1` 옵션으로 `data/raw/DeepPCB` 경로에 클론합니다.

```bash
git clone --depth 1 [https://github.com/tangsanli5201/DeepPCB.git](https://github.com/tangsanli5201/DeepPCB.git) data/raw/DeepPCB
```

### 2. 다운로드 및 내부 구조 확인
```bash
ls data/raw/DeepPCB
ls data/raw/DeepPCB/PCBData
```

```text
data/raw/DeepPCB/
├── LICENSE
├── PCBData/
│   ├── group00041/
│   ├── group12000/
│   ├── group12100/
│   ├── group12300/
│   ├── group13000/
│   ├── group20085/
│   ├── group44000/
│   ├── group50600/
│   ├── group77000/
│   ├── group90100/
│   ├── group92000/
│   ├── trainval.txt
│   └── test.txt
├── README.md
├── evaluation/
├── fig/
└── tools/
```
