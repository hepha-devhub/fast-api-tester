# FastAPI Repo Demo

FastAPI를 이용해 GitHub/Git 흐름(로컬 커밋/브랜치/PR)을 연습하기 위한 최소 샘플입니다.

## 실행

```powershell
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1

pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

브라우저에서:
- `http://127.0.0.1:8000/health`

## 배포(로컬 운영용)
`--reload`는 개발용이라, 운영(배포)에서는 아래처럼 `--reload`를 빼고 실행하세요.

```powershell
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

## 빠른 실행
PowerShell에서 아래처럼 한 줄로 실행할 수 있습니다.

```powershell
.\run.ps1
```

필요하면 개발 모드로(핫리로드) 이렇게도 실행할 수 있어요.

```powershell
.\run.ps1 -Reload
```

## 배포(Docker)
Docker Desktop이 설치되어 있어야 합니다.

```powershell
docker build -t fastapi-repo-demo .
docker run --rm -p 8000:8000 fastapi-repo-demo
```

브라우저에서:
- `http://127.0.0.1:8000/health`

## Git 연습 아이디어
- `git init` → `commit` → `switch -c feature/*` → PR 흐름(가능하면)

