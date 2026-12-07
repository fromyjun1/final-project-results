# 03. 클로드 코드 설치 & 손글씨 인식 프로그램

클로드 코드를 설치하고, MNIST 데이터세트로 학습한 CNN으로 **손글씨 숫자를 인식하는 프로그램**을 만드는 실습입니다. `/init`으로 CLAUDE.md를 만들고, `#` 단축 지시어와 폴더별 CLAUDE.md(계층 구조)로 규칙을 관리합니다.

## 폴더 구조
```
Study-01/
├─ CLAUDE.md                  # 공통 규칙 (/init + # 규칙 추가)
├─ requirements.txt
├─ run_digit_recognition.bat  # 탐색기에서 더블 클릭으로 실행
├─ desktop_version/           # Tkinter 데스크톱 버전 + 전용 CLAUDE.md
│  └─ digit_recognition.py
└─ web_version/               # Flask 웹 버전 + 전용 CLAUDE.md
   ├─ app.py
   └─ templates/index.html
```

## 실행 방법
```bash
cd Study-01
pip install -r requirements.txt
python desktop_version/digit_recognition.py   # 데스크톱 버전
python web_version/app.py                     # 웹 버전 → http://localhost:5000
```
- 처음 실행하면 MNIST로 CNN을 학습해 `mnist_cnn.keras`로 저장합니다. CPU 기준 1~2분 정도 걸리고, 이후 실행부터는 저장된 모델을 불러옵니다.
- Windows에서는 `run_digit_recognition.bat`을 더블 클릭해도 실행됩니다.

## 사용한 프롬프트
[prompts.md](prompts.md) 참고
