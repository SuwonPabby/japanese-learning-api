# 프로젝트 설정 가이드

이 문서는 Japanese Learning 프로젝트의 전체 설정 과정을 안내합니다.

---

## 1. GitHub Repository 설정

### 1.1 Branch Protection Rules (main)

main 브랜치를 보호하여 코드 품질을 유지합니다.

1. Repository의 **Settings** 탭으로 이동
2. 왼쪽 메뉴에서 **Branches** 클릭
3. **Add branch ruleset** 또는 **Add rule** 클릭
4. Branch name pattern: `main`
5. 다음 항목들을 체크:

   - [x] **Require a pull request before merging**
     - [x] Require approvals (선택사항, 팀 규모에 따라)

   - [x] **Require status checks to pass before merging**
     - 필수 status checks 추가:
       - `backend-test`
       - `frontend-test` (선택사항)

   - [x] **Do not allow bypassing the above settings**
     - 관리자도 규칙을 우회할 수 없음

6. **Create** 또는 **Save changes** 클릭

---

## 2. GitHub Secrets 설정

CI/CD 파이프라인에서 사용할 비밀 값들을 설정합니다.

### 2.1 Secrets 추가 방법

1. Repository의 **Settings** 탭으로 이동
2. 왼쪽 메뉴에서 **Secrets and variables** → **Actions** 클릭
3. **New repository secret** 클릭

### 2.2 필요한 Secrets 목록

| Secret Name | 설명 | 획득 방법 |
|-------------|------|----------|
| `SUPABASE_URL` | Supabase 프로젝트 URL | Supabase Dashboard → Settings → API |
| `SUPABASE_KEY` | Supabase anon/public key | Supabase Dashboard → Settings → API |
| `GEMINI_API_KEY` | Google AI Studio API key | https://makersuite.google.com/app/apikey |
| `KOYEB_API_TOKEN` | Koyeb API 토큰 | Koyeb Dashboard → Account → API |

### 2.3 GitHub Container Registry 권한

GHCR 사용을 위해 `GITHUB_TOKEN`은 자동으로 제공됩니다.
추가 설정이 필요한 경우:

1. **Settings** → **Actions** → **General**
2. **Workflow permissions** 섹션에서:
   - [x] Read and write permissions
   - [x] Allow GitHub Actions to create and approve pull requests

---

## 3. Supabase 설정

### 3.1 프로젝트 생성

1. https://supabase.com 접속 및 로그인
2. **New project** 클릭
3. 프로젝트 이름, 데이터베이스 비밀번호, 리전 설정
4. **Create new project** 클릭

### 3.2 데이터베이스 스키마 설정

1. Supabase Dashboard에서 **SQL Editor** 열기
2. `database/schema.sql` 파일의 내용 복사
3. SQL Editor에 붙여넣기 후 **Run** 클릭

### 3.3 API 키 확인

1. **Settings** → **API** 이동
2. 다음 값들을 복사:
   - **Project URL** → `SUPABASE_URL`
   - **anon public** key → `SUPABASE_KEY`

### 3.4 Row Level Security (RLS)

스키마에 RLS 정책이 포함되어 있습니다. 추가 정책이 필요한 경우:

```sql
-- 예시: 인증된 사용자만 데이터 읽기 허용
ALTER TABLE your_table ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Allow authenticated read" ON your_table
    FOR SELECT TO authenticated
    USING (true);
```

---

## 4. Koyeb 설정

### 4.1 계정 설정

1. https://koyeb.com 접속 및 가입
2. 이메일 인증 완료
3. **Account** → **API** 에서 API 토큰 생성

### 4.2 GitHub Container Registry 연동

GHCR에서 private 이미지를 pull하려면:

1. Koyeb Dashboard → **Secrets** 이동
2. **Create Secret** 클릭
3. 다음 정보 입력:
   - Name: `ghcr`
   - Type: **Docker Registry**
   - Registry: `ghcr.io`
   - Username: `your-github-username`
   - Password: GitHub Personal Access Token (with `read:packages` 권한)

### 4.3 환경변수 Secrets 생성

Koyeb에서 환경변수를 Secrets로 관리합니다:

1. **Secrets** 페이지에서 다음 Secrets 생성:
   - `supabase-url`: Supabase 프로젝트 URL
   - `supabase-key`: Supabase anon key
   - `gemini-api-key`: Google AI API key

### 4.4 수동 배포 (첫 배포 시)

첫 배포는 GitHub Actions 대신 수동으로 할 수 있습니다:

1. **Create App** 클릭
2. App name: `japanese-learning`
3. **Docker** 선택
4. Image: `ghcr.io/YOUR_USERNAME/YOUR_REPO/backend:latest`
5. Registry secret: `ghcr` 선택
6. 환경변수 설정 (위에서 생성한 Secrets 연결)
7. Port: `8000`
8. Health check: `/health`
9. Region: 원하는 리전 선택
10. Instance: `nano` (무료 티어)
11. **Deploy** 클릭

---

## 5. 로컬 개발 환경 설정

### 5.1 Backend 설정

```bash
# 프로젝트 클론
git clone https://github.com/YOUR_USERNAME/YOUR_REPO.git
cd YOUR_REPO

# Backend 설정
cd backend

# 환경변수 설정
cp .env.example .env
# .env 파일을 열어 실제 값 입력

# 의존성 설치 (uv 사용)
uv sync

# 개발 서버 실행
./scripts/dev.sh
# 또는
uv run uvicorn app.main:app --reload
```

### 5.2 Frontend 설정

```bash
cd frontend

# 의존성 설치
npm install

# 개발 서버 실행
npm run dev
```

### 5.3 Docker로 실행

```bash
cd backend

# 개발 환경
docker compose up --build

# 프로덕션 이미지 빌드 테스트
docker build -t japanese-backend:local .
docker run -p 8000:8000 --env-file .env japanese-backend:local
```

---

## 6. CI/CD 워크플로우

### 6.1 CI (Pull Request 테스트)

PR을 main에 올리면 자동으로 실행:

- **backend-test**: Ruff 린트, 타입 체크, pytest 실행
- **frontend-test**: TypeScript 체크, ESLint, 빌드 확인

### 6.2 CD (배포)

Release를 publish하면 자동으로 실행:

1. Docker 이미지 빌드
2. GHCR에 push
3. Koyeb에 배포

### 6.3 Release 생성 방법

```bash
# 새 버전 태그 생성
git tag v1.0.0
git push origin v1.0.0

# GitHub에서 Release 생성
# 1. Releases 페이지 이동
# 2. "Create a new release" 클릭
# 3. 태그 선택 (v1.0.0)
# 4. Release notes 작성
# 5. "Publish release" 클릭
```

---

## 7. 문제 해결

### CI가 실패할 때

1. **Ruff 에러**: `uv run ruff check --fix app` 실행
2. **Type 에러**: 타입 힌트 수정
3. **Test 실패**: 테스트 코드 또는 구현 수정

### 배포가 실패할 때

1. **Docker 빌드 실패**: 로컬에서 먼저 빌드 테스트
2. **Koyeb 배포 실패**: Koyeb 로그 확인
3. **환경변수 누락**: Secrets 설정 확인

### Health check 실패

애플리케이션에 `/health` 엔드포인트가 있는지 확인:

```python
@app.get("/health")
def health_check():
    return {"status": "healthy"}
```

---

## 8. 연락처 및 리소스

- **Supabase 문서**: https://supabase.com/docs
- **Koyeb 문서**: https://www.koyeb.com/docs
- **FastAPI 문서**: https://fastapi.tiangolo.com
- **uv 문서**: https://docs.astral.sh/uv
