# Fresenius Error Knowledge Base Roadmap

## Phase 1 - OCR Foundation ✅

- RapidOCR 구축
- OCR Fix Dictionary 구축
- Error Memory Parsing
- Error Code 추출
- JSON 생성

Completed:
- run_ocr.py
- ocr_parser.py
- ocr_fix.py

---

## Phase 2 - ICC Integration ✅

- ICC 자동 수집
- Selenium 검색 엔진
- ICC Message 수집
- ICC Master 생성

Completed:
- scrape_icc.py
- build_icc_master.py
- icc_master.json

---

## Phase 3 - Error Master ✅

- OCR 데이터 분석
- ICC 데이터 매칭
- OCR ↔ ICC Matching
- Error Master 생성

Completed:
- build_error_master.py
- error_master.json

---

## Phase 4 - Search UI 🔄

Current Stage

Completed:
- Streamlit UI
- Error Code 검색
- Suggested Message 조회
- OCR Search 기능
- OCR 결과 다중 Code 추출
- OCR 결과 필터링

In Progress:
- UI 단순화
- Error Memory 중심 구조
- OCR Search UX 개선

---

## Phase 5 - Field Knowledge Base 🔄

Planned

- TECH_FieldIssue_DB SharePoint List 연동
- ErrorCode 기반 사례 조회
- Resolution 조회
- 좋아요(Like) 기능
- 조회수(Views) 기능
- Verified 기능

Data Source:
- TECH_FieldIssue_DB List 【1-cdc83c】

---

## Phase 6 - FSE Portal

Planned

Workflow

Photo Upload
↓
OCR
↓
Error Code
↓
Error Memory
↓
OCR Search
↓
Field Cases
↓
Resolution

---

## Phase 7 - Enterprise Version

Future

- SharePoint Integration
- Power Automate
- Power Apps
- HTML UI
- Multi User Support
- Mobile Usage

---

## Long-Term Goal

Fresenius Error Intelligence Platform

Data Sources

- OCR
- ICC
- Field Experience
- SharePoint List

Target Users

- FSE
- Technical Support
- Training Engineers

Purpose

빠른 장애 진단
현장 노하우 공유
Error Code Knowledge Base 구축
