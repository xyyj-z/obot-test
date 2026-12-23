# obot-test

FastAPI 기본 프로젝트입니다.

## 설치

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## 실행

```bash
fastapi dev app/main.py
```

- API: http://127.0.0.1:8000
- 문서(Swagger UI): http://127.0.0.1:8000/docs

## 테스트

```bash
python -m pytest
```
