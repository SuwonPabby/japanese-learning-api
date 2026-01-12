-- ============================================
-- Japanese Learning App - Sample Data
-- 테스트용 샘플 데이터
-- ============================================

-- 샘플 레슨 추가
INSERT INTO lessons (id, name, audio_file_name) VALUES
    ('11111111-1111-1111-1111-111111111111', 'Lesson 01 - 기초 인사', 'lesson01.mp3');

-- 샘플 표현 추가
INSERT INTO expressions (lesson_id, japanese, korean, reading, notes) VALUES
    ('11111111-1111-1111-1111-111111111111', 'こんにちは', '안녕하세요', 'こんにちは', '낮 인사 (점심~저녁 전)'),
    ('11111111-1111-1111-1111-111111111111', 'おはようございます', '좋은 아침입니다', 'おはようございます', '아침 인사 (정중한 표현)'),
    ('11111111-1111-1111-1111-111111111111', 'こんばんは', '좋은 저녁입니다', 'こんばんは', '저녁 인사'),
    ('11111111-1111-1111-1111-111111111111', 'ありがとうございます', '감사합니다', 'ありがとうございます', '정중한 감사 표현'),
    ('11111111-1111-1111-1111-111111111111', 'すみません', '죄송합니다 / 실례합니다', 'すみません', '사과 또는 주의를 끌 때 사용');

-- 추가 레슨 (선택적)
INSERT INTO lessons (id, name, audio_file_name) VALUES
    ('22222222-2222-2222-2222-222222222222', 'Lesson 02 - 자기소개', 'lesson02.mp3');

INSERT INTO expressions (lesson_id, japanese, korean, reading, notes) VALUES
    ('22222222-2222-2222-2222-222222222222', '私は田中です', '저는 다나카입니다', 'わたしはたなかです', '자기소개 기본 패턴'),
    ('22222222-2222-2222-2222-222222222222', 'はじめまして', '처음 뵙겠습니다', 'はじめまして', '첫 만남 인사'),
    ('22222222-2222-2222-2222-222222222222', 'どうぞよろしくお願いします', '잘 부탁드립니다', 'どうぞよろしくおねがいします', '정중한 인사');

-- 샘플 학습 기록 (선택적)
-- 실제 expression의 id를 사용해야 하므로, 아래는 예시용 주석 처리
/*
INSERT INTO learning_history (expression_id, is_correct, mode)
SELECT id, true, 'jp_to_kr' FROM expressions WHERE japanese = 'こんにちは';

INSERT INTO learning_history (expression_id, is_correct, mode)
SELECT id, false, 'kr_to_jp' FROM expressions WHERE japanese = 'ありがとうございます';
*/

-- 확인용 쿼리
-- SELECT l.name, e.japanese, e.korean FROM lessons l JOIN expressions e ON l.id = e.lesson_id;
