# Database Schema for Japanese Learning App

Supabase(PostgreSQL) 기반의 일본어 학습 앱 데이터베이스 스키마입니다.

## 파일 구성

```
database/
├── schema.sql    # 테이블, 인덱스, 트리거 정의
├── seed.sql      # 테스트용 샘플 데이터
└── README.md     # 이 파일
```

## 테이블 구조

### lessons
학습 레슨 정보를 저장합니다.
| 컬럼 | 타입 | 설명 |
|------|------|------|
| id | UUID | Primary Key |
| name | VARCHAR(255) | 레슨 이름 |
| audio_file_name | VARCHAR(255) | 오디오 파일명 |
| created_at | TIMESTAMP | 생성일시 |
| updated_at | TIMESTAMP | 수정일시 |

### expressions
일본어 표현(단어/문장)을 저장합니다.
| 컬럼 | 타입 | 설명 |
|------|------|------|
| id | UUID | Primary Key |
| lesson_id | UUID | 레슨 FK |
| japanese | TEXT | 일본어 |
| korean | TEXT | 한국어 번역 |
| reading | TEXT | 발음/읽기 (optional) |
| notes | TEXT | 메모 (optional) |
| created_at | TIMESTAMP | 생성일시 |

### difficult_expressions
틀린 표현(오답 노트)을 관리합니다.
| 컬럼 | 타입 | 설명 |
|------|------|------|
| id | UUID | Primary Key |
| expression_id | UUID | 표현 FK (UNIQUE) |
| wrong_count | INTEGER | 틀린 횟수 |
| created_at | TIMESTAMP | 생성일시 |
| updated_at | TIMESTAMP | 수정일시 |

### learning_history
학습 기록을 저장합니다.
| 컬럼 | 타입 | 설명 |
|------|------|------|
| id | UUID | Primary Key |
| expression_id | UUID | 표현 FK |
| is_correct | BOOLEAN | 정답 여부 |
| mode | VARCHAR(20) | 'jp_to_kr' 또는 'kr_to_jp' |
| created_at | TIMESTAMP | 생성일시 |

## Supabase 적용 방법

### 1. Supabase 프로젝트 생성

1. [Supabase](https://supabase.com) 접속 및 로그인
2. **New Project** 클릭
3. 프로젝트 이름, 데이터베이스 비밀번호, 리전(Northeast Asia - Tokyo 추천) 설정
4. **Create new project** 클릭 후 약 2분 대기

### 2. SQL Editor에서 스키마 실행

1. 좌측 메뉴에서 **SQL Editor** 클릭
2. **New query** 클릭
3. `schema.sql` 파일 내용을 복사하여 붙여넣기
4. **Run** 버튼 클릭 (또는 Cmd/Ctrl + Enter)
5. 성공 메시지 확인

### 3. 샘플 데이터 추가 (선택)

1. SQL Editor에서 새 쿼리 생성
2. `seed.sql` 파일 내용을 복사하여 붙여넣기
3. **Run** 버튼 클릭

### 4. API URL과 anon key 확인

앱에서 Supabase에 연결하려면 API URL과 anon key가 필요합니다.

1. 좌측 메뉴에서 **Project Settings** (톱니바퀴 아이콘) 클릭
2. **API** 탭 선택
3. 아래 정보를 복사하여 앱 환경변수에 설정:

```
Project URL:  https://xxxxxxxxxxxxx.supabase.co
anon (public): eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

### 5. 앱 환경변수 설정

`.env.local` 파일 생성:

```env
NEXT_PUBLIC_SUPABASE_URL=https://xxxxxxxxxxxxx.supabase.co
NEXT_PUBLIC_SUPABASE_ANON_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

## Row Level Security (RLS) 설정

현재는 개인 프로젝트용으로 RLS가 비활성화되어 있습니다.

### 개인 프로젝트 (RLS 비활성화)

Supabase Dashboard에서:
1. **Authentication** > **Policies** 이동
2. 각 테이블에 RLS가 비활성화되어 있는지 확인
3. 또는 schema.sql의 "Allow all access" 정책 주석 해제 후 실행

### 다중 사용자 지원 시

1. 각 테이블에 `user_id UUID REFERENCES auth.users(id)` 컬럼 추가
2. schema.sql의 RLS 정책 주석 해제 후 수정
3. 앱에서 Supabase Auth 구현

## 유용한 쿼리

```sql
-- 레슨별 표현 개수 확인
SELECT l.name, COUNT(e.id) as expression_count
FROM lessons l
LEFT JOIN expressions e ON l.id = e.lesson_id
GROUP BY l.id, l.name;

-- 어려운 표현 조회 (틀린 횟수 순)
SELECT e.japanese, e.korean, d.wrong_count
FROM difficult_expressions d
JOIN expressions e ON d.expression_id = e.id
ORDER BY d.wrong_count DESC;

-- 최근 학습 기록 조회
SELECT e.japanese, e.korean, h.is_correct, h.mode, h.created_at
FROM learning_history h
JOIN expressions e ON h.expression_id = e.id
ORDER BY h.created_at DESC
LIMIT 20;

-- 정답률 통계
SELECT
    COUNT(*) as total,
    SUM(CASE WHEN is_correct THEN 1 ELSE 0 END) as correct,
    ROUND(AVG(CASE WHEN is_correct THEN 1.0 ELSE 0.0 END) * 100, 1) as accuracy_percent
FROM learning_history;
```

## 문제 해결

### "permission denied" 오류
- RLS가 활성화되어 있는데 정책이 없는 경우 발생
- 해결: RLS 비활성화 또는 "Allow all access" 정책 추가

### "duplicate key" 오류
- 이미 같은 데이터가 있는 경우 발생
- 해결: 기존 데이터 삭제 후 재시도

### 테이블이 보이지 않음
- schema.sql 실행 중 오류 발생 가능
- 해결: SQL Editor에서 오류 메시지 확인 후 수정
