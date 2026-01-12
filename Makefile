.PHONY: install dev test lint type-check docker-build docker-run clean

# 의존성 설치
install:
	uv sync --dev

# 개발 서버 실행
dev:
	uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# 테스트 실행
test:
	uv run pytest tests/ -v

# 단위 테스트만
test-unit:
	uv run pytest tests/unit/ -v

# 린트 체크
lint:
	uv run ruff check .

# 린트 자동 수정
lint-fix:
	uv run ruff check . --fix

# 타입 체크
type-check:
	uv run ty check

# Docker 이미지 빌드
docker-build:
	docker build -t japanese-learning-api:latest .

# Docker 컨테이너 실행
docker-run:
	docker run -p 8000:8000 --env-file .env japanese-learning-api:latest

# docker-compose로 실행
docker-up:
	docker-compose up -d

docker-down:
	docker-compose down

# 캐시 정리
clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	rm -rf .pytest_cache .ruff_cache
