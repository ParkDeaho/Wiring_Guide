# 배선 방법 안내서 작업 지시서 버전 이력

이 파일은 `WiringGuide` 작업 지시서와 배선 방법 안내서 작성 규칙의 변경 이력을 기록한다.

## 기록 규칙

- 새 규칙을 추가하거나 기존 규칙을 변경하면 이 파일에 항목을 추가한다.
- 최종 산출물 버전은 `00_WIRING_GUIDE_CONFIG.yaml`의 `document.version`과 맞춘다.
- 날짜는 `YYYY-MM-DD` 형식으로 기록한다.
- 변경 유형은 `major`, `minor`, `patch` 중 하나를 사용한다.

## 이력

| Version | Date | Author | Change Type | Summary |
|---|---|---|---|---|
| V001 | 2026-06-26 | Codex | major | WiringGuide 초기 작업 지시서 구조 생성, 버전 파일명 규칙 및 이력 관리 규칙 추가 |
| V002 | 2026-06-26 | Codex | minor | Guide input 폴더에 연동 장비 매뉴얼, 센서 데이터시트, 부하 사양서 PDF를 함께 넣고 config에 명시해 사용하는 규칙 추가 |
| V003 | 2026-06-26 | Codex | patch | Guide input 폴더에 추가된 실제 스텝모터 관련 PDF 파일명을 config의 equipment_manuals에 반영하고 산출물 파일명을 V003으로 갱신 |
| V004 | 2026-06-29 | Codex | major | 다른 프로젝트에서도 재사용할 수 있도록 산출물 기본명을 회로도 PDF 파일명 기준으로 생성하는 규칙 추가 |
