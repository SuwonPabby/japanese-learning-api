# Japanese Learning API

FastAPI 기반 일본어 학습 백엔드 API

## 기술 스택

- **Framework**: FastAPI
- **Python Version**: 3.12+
- **Package Manager**: uv
- **Database**: Supabase
- **AI**: Google Gemini

## 로컬 개발 환경 설정

### 사전 요구사항

- Python 3.12+
- [uv](https://docs.astral.sh/uv/) (Python 패키지 매니저)
- Docker (선택사항)

### 설치

```bash
# 1. 저장소 클론
git clone <repository-url>
cd japanese-learning-api

# 2. 환경 변수 설정
cp .env.example .env
# .env 파일을 편집하여 실제 값 입력

# 3. 의존성 설치
make install
# 또는
uv sync --dev

# 4. 개발 서버 실행
make dev
# 또는
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Docker로 실행

### Docker 이미지 빌드

```bash
make docker-build
# 또는
docker build -t japanese-learning-api:latest .
```

### Docker 컨테이너 실행

```bash
make docker-run
# 또는
docker run -p 8000:8000 --env-file .env japanese-learning-api:latest
```

### Docker Compose 사용

```bash
# 개발 환경 시작
make docker-up
# 또는
docker-compose up -d

# 개발 환경 종료
make docker-down
# 또는
docker-compose down
```

## 테스트 실행

```bash
# 전체 테스트
make test
# 또는
uv run pytest tests/ -v

# 단위 테스트만
make test-unit
# 또는
uv run pytest tests/unit/ -v
```

## 코드 품질

```bash
# 린트 체크
make lint

# 린트 자동 수정
make lint-fix

# 타입 체크
make type-check

# 캐시 정리
make clean
```

## 환경 변수

| 변수명 | 설명 | 필수 |
|--------|------|------|
| `SUPABASE_URL` | Supabase 프로젝트 URL | Yes |
| `SUPABASE_KEY` | Supabase anon 키 | Yes |
| `GEMINI_API_KEY` | Google Gemini API 키 | Yes |
| `APP_NAME` | 애플리케이션 이름 | No |
| `APP_VERSION` | 애플리케이션 버전 | No |
| `DEBUG` | 디버그 모드 활성화 | No |
| `ENV` | 환경 (development/staging/production) | No |
| `CORS_ORIGINS` | 허용된 CORS 오리진 | No |

## API 문서

개발 서버 실행 후:

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
- Health Check: http://localhost:8000/health

## 프로젝트 구조

```
japanese-learning-api/
├── app/
│   ├── api/           # API 엔드포인트
│   ├── core/          # 핵심 설정
│   ├── models/        # 데이터 모델
│   ├── repositories/  # 데이터 접근 계층
│   ├── services/      # 비즈니스 로직
│   └── main.py        # 애플리케이션 진입점
├── tests/             # 테스트 코드
├── database/          # 데이터베이스 스키마
├── scripts/           # 유틸리티 스크립트
├── Dockerfile         # 프로덕션 Docker 설정
├── docker-compose.yml # 개발 환경 Docker Compose
├── Makefile           # 개발 명령어
└── pyproject.toml     # 프로젝트 설정
```

## Makefile 명령어

| 명령어 | 설명 |
|--------|------|
| `make install` | 의존성 설치 |
| `make dev` | 개발 서버 실행 |
| `make test` | 전체 테스트 실행 |
| `make test-unit` | 단위 테스트 실행 |
| `make lint` | 린트 체크 |
| `make lint-fix` | 린트 자동 수정 |
| `make type-check` | 타입 체크 |
| `make docker-build` | Docker 이미지 빌드 |
| `make docker-run` | Docker 컨테이너 실행 |
| `make docker-up` | Docker Compose 시작 |
| `make docker-down` | Docker Compose 종료 |
| `make clean` | 캐시 정리 |
