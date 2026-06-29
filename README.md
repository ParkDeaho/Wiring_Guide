# WiringGuide

오토샘플러 회로도와 KiCad 설계 파일을 기준으로 `배선 방법 안내서`를 작성하기 위한 Codex 작업 지시서 패키지입니다.

## 목적

- 회로도 PDF, KiCad 회로도, PCB, DRC 자료를 바탕으로 작업자가 이해하기 쉬운 배선 안내서를 만든다.
- 결과물은 PowerPoint 문서로 생성한다.
- 문서 규칙, 검증 항목, 버전 이력은 계속 추가될 수 있도록 분리해서 관리한다.

## 폴더 구조

```text
Guide/
  input/
    원본 회로도 PDF, 참고 이미지, 추가 자료를 넣는 폴더
  output/
    생성된 PPTX, report, 검토 파일이 생성되는 폴더
  codex_work_instruction/
    00_WIRING_GUIDE_CONFIG.yaml
    01_WIRING_GUIDE_RULE.md
    02_CODEX_FINAL_PROMPT.md
    03_CHECKLIST.md
    04_VERSION_HISTORY.md
```

## 기본 사용 방법

1. `Guide/input/`에 회로도 PDF, 연동 장비 매뉴얼, 센서 데이터시트, 참고 자료를 넣는다.
2. `Guide/codex_work_instruction/00_WIRING_GUIDE_CONFIG.yaml`의 입력/출력 경로와 문서 버전을 확인한다.
3. Codex는 `02_CODEX_FINAL_PROMPT.md`를 기준으로 안내서를 생성한다.
4. 결과물은 `Guide/output/`에 생성한다.
5. 최종 파일명은 반드시 `_Vxxx` 형식의 버전을 포함한다.

예:

```text
WiringGuide_AutoSampler_V001.pptx
WiringGuide_AutoSampler_Report_V001.md
```

## 중요 원칙

- `Guide/input`의 원본 파일은 수정하지 않는다.
- 산출물은 `Guide/output`에만 생성한다.
- 지시서가 변경되면 `04_VERSION_HISTORY.md`에 변경 이력을 기록한다.
- 최종 안내서 버전은 `00_WIRING_GUIDE_CONFIG.yaml`의 `document.version` 값을 따른다.
- 여러 PDF를 넣을 수 있지만, Codex가 사용할 파일은 반드시 config의 `input` 항목에 명시한다.
