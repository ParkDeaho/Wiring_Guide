# Codex 최종 작업 지시문

오토샘플러 배선 방법 안내서를 생성한다.

## 작업 기준

1. 반드시 `Guide/codex_work_instruction/00_WIRING_GUIDE_CONFIG.yaml`을 읽는다.
2. 반드시 `Guide/codex_work_instruction/01_WIRING_GUIDE_RULE.md`를 읽는다.
3. 입력 파일은 config의 `input` 항목에 지정된 파일을 우선 사용한다.
4. 원본 `Guide/input` 파일은 수정하지 않는다.
5. 출력 PPTX와 Report MD는 config의 `output` 항목에 지정된 `Guide/output` 경로에 생성한다.
6. 최종 파일명에는 반드시 config의 `input.schematic_pdf` 파일명과 `document.version` 값을 포함한다.
   - 예: `오토샘플러 회로도.pdf` + `V004` -> `WiringGuide_오토샘플러_회로도_V004.pptx`
   - Report는 `WiringGuide_오토샘플러_회로도_Report_V004.md` 형식을 사용한다.
   - Preview 폴더는 `preview_오토샘플러_회로도_V004` 형식을 사용한다.
7. 지시서 또는 안내서 규칙을 수정했다면 `04_VERSION_HISTORY.md`에 변경 이력을 기록한다.

## 필수 산출물

- 배선 방법 안내서 PPTX
- 작업 Report MD
- 필요 시 렌더링 preview 이미지

## 필수 문서 구성

PPTX에는 다음 내용을 포함한다.

- 표지
- 전체 배선 흐름
- PCB 배선 공통 규칙
- 전원부 배선 방법
- MCU 및 기준 신호 배선
- UART / RS232 / RS485 배선
- Digital Input 배선
- Digital Output 배선
- Analog / 센서 입력 배선
- Temperature / Weight 배선
- 배선 완료 체크리스트

## 작성 원칙

- 회로도 이미지를 필요한 슬라이드에 삽입한다.
- 연동 장비 매뉴얼과 데이터시트가 config에 지정되어 있으면 배선 핀맵, 정격, 극성, 신호명 확인에 참고한다.
- config에 지정되지 않은 PDF는 임의로 근거 자료로 사용하지 않는다.
- 작업자가 바로 확인할 수 있도록 배선 순서, 신호명, 주의사항을 짧고 명확하게 쓴다.
- 확정되지 않은 전류값, 케이블 굵기, 커넥터 정격은 추정하지 않는다.
- 확정되지 않은 항목은 `추가 확인 필요`로 표시한다.
- 한글 깨짐, 텍스트 겹침, 이미지 잘림이 없도록 렌더링 확인한다.

## 버전 규칙

현재 버전은 `00_WIRING_GUIDE_CONFIG.yaml`의 `document.version`을 따른다.
산출물 기본명은 `input.schematic_pdf`의 파일명에서 확장자를 뺀 값을 기준으로 한다.

예:

- `오토샘플러 회로도.pdf` + `V004` -> `WiringGuide_오토샘플러_회로도_V004.pptx`
- `장비A 회로도.pdf` + `V001` -> `WiringGuide_장비A_회로도_V001.pptx`

Report도 같은 버전을 사용한다.

예:

- `WiringGuide_오토샘플러_회로도_Report_V004.md`
- `WiringGuide_장비A_회로도_Report_V001.md`

## 작업 완료 보고

작업 완료 후 다음을 보고한다.

- 생성된 PPTX 파일 경로
- 생성된 Report MD 파일 경로
- 문서 버전
- 생성 슬라이드 수
- 사용한 입력 파일
- 사용한 연동 장비 매뉴얼/데이터시트
- 추가 확인 필요 항목
- 렌더링/검증 성공 여부
