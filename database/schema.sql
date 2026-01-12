-- ============================================
-- Japanese Learning App - Database Schema
-- For Supabase (PostgreSQL)
-- ============================================

-- ============================================
-- 1. TABLES
-- ============================================

-- Lessons 테이블: 학습 레슨 관리
CREATE TABLE lessons (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(255) NOT NULL,
    audio_file_name VARCHAR(255),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

COMMENT ON TABLE lessons IS '학습 레슨 테이블';
COMMENT ON COLUMN lessons.name IS '레슨 이름';
COMMENT ON COLUMN lessons.audio_file_name IS '오디오 파일명';

-- Expressions 테이블: 일본어 표현 (단어/문장)
CREATE TABLE expressions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    lesson_id UUID NOT NULL REFERENCES lessons(id) ON DELETE CASCADE,
    japanese TEXT NOT NULL,
    korean TEXT NOT NULL,
    reading TEXT,
    notes TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

COMMENT ON TABLE expressions IS '일본어 표현 테이블';
COMMENT ON COLUMN expressions.japanese IS '일본어 텍스트';
COMMENT ON COLUMN expressions.korean IS '한국어 번역';
COMMENT ON COLUMN expressions.reading IS '발음/읽기 (히라가나)';
COMMENT ON COLUMN expressions.notes IS '메모/추가 설명';

-- Difficult Expressions 테이블: 틀린 표현 관리
CREATE TABLE difficult_expressions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    expression_id UUID NOT NULL UNIQUE REFERENCES expressions(id) ON DELETE CASCADE,
    wrong_count INTEGER DEFAULT 1,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

COMMENT ON TABLE difficult_expressions IS '어려운 표현 (오답 노트)';
COMMENT ON COLUMN difficult_expressions.wrong_count IS '틀린 횟수';

-- Learning History 테이블: 학습 기록
CREATE TABLE learning_history (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    expression_id UUID NOT NULL REFERENCES expressions(id) ON DELETE CASCADE,
    is_correct BOOLEAN NOT NULL,
    mode VARCHAR(20) CHECK (mode IN ('jp_to_kr', 'kr_to_jp')),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

COMMENT ON TABLE learning_history IS '학습 기록 테이블';
COMMENT ON COLUMN learning_history.is_correct IS '정답 여부';
COMMENT ON COLUMN learning_history.mode IS '학습 모드 (jp_to_kr: 일→한, kr_to_jp: 한→일)';

-- ============================================
-- 2. INDEXES
-- ============================================

-- expressions 테이블 인덱스: lesson_id로 빠른 조회
CREATE INDEX idx_expressions_lesson_id ON expressions(lesson_id);

-- difficult_expressions 테이블 인덱스: expression_id로 빠른 조회
CREATE INDEX idx_difficult_expression_id ON difficult_expressions(expression_id);

-- learning_history 테이블 인덱스
CREATE INDEX idx_history_expression_id ON learning_history(expression_id);
CREATE INDEX idx_history_created_at ON learning_history(created_at DESC);

-- ============================================
-- 3. TRIGGER FUNCTION: updated_at 자동 갱신
-- ============================================

CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

-- lessons 테이블 트리거
CREATE TRIGGER trigger_lessons_updated_at
    BEFORE UPDATE ON lessons
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();

-- difficult_expressions 테이블 트리거
CREATE TRIGGER trigger_difficult_expressions_updated_at
    BEFORE UPDATE ON difficult_expressions
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();

-- ============================================
-- 4. ROW LEVEL SECURITY (RLS)
-- ============================================
-- 현재는 개인 프로젝트이므로 RLS를 비활성화 상태로 둡니다.
-- 나중에 인증이 필요할 경우 아래 주석을 해제하고 정책을 추가하세요.

/*
-- RLS 활성화
ALTER TABLE lessons ENABLE ROW LEVEL SECURITY;
ALTER TABLE expressions ENABLE ROW LEVEL SECURITY;
ALTER TABLE difficult_expressions ENABLE ROW LEVEL SECURITY;
ALTER TABLE learning_history ENABLE ROW LEVEL SECURITY;

-- 인증된 사용자만 접근 가능하도록 정책 설정 (예시)
-- user_id 컬럼을 각 테이블에 추가한 후 사용

CREATE POLICY "Users can view their own lessons"
    ON lessons FOR SELECT
    USING (auth.uid() = user_id);

CREATE POLICY "Users can insert their own lessons"
    ON lessons FOR INSERT
    WITH CHECK (auth.uid() = user_id);

CREATE POLICY "Users can update their own lessons"
    ON lessons FOR UPDATE
    USING (auth.uid() = user_id);

CREATE POLICY "Users can delete their own lessons"
    ON lessons FOR DELETE
    USING (auth.uid() = user_id);

-- 다른 테이블들도 동일한 패턴으로 정책 추가
*/

-- 개인 프로젝트용: 모든 접근 허용 (anon key 사용 시)
-- Supabase Dashboard > Settings > API에서
-- "Enable Row Level Security" 체크 해제 상태로 유지
-- 또는 아래처럼 모든 접근을 허용하는 정책 추가:

/*
ALTER TABLE lessons ENABLE ROW LEVEL SECURITY;
CREATE POLICY "Allow all access to lessons" ON lessons FOR ALL USING (true) WITH CHECK (true);

ALTER TABLE expressions ENABLE ROW LEVEL SECURITY;
CREATE POLICY "Allow all access to expressions" ON expressions FOR ALL USING (true) WITH CHECK (true);

ALTER TABLE difficult_expressions ENABLE ROW LEVEL SECURITY;
CREATE POLICY "Allow all access to difficult_expressions" ON difficult_expressions FOR ALL USING (true) WITH CHECK (true);

ALTER TABLE learning_history ENABLE ROW LEVEL SECURITY;
CREATE POLICY "Allow all access to learning_history" ON learning_history FOR ALL USING (true) WITH CHECK (true);
*/
