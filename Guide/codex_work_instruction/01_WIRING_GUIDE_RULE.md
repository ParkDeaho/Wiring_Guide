# 배선 방법 안내서 작성 규칙

## 1. 입력/출력

- 반드시 `00_WIRING_GUIDE_CONFIG.yaml`을 먼저 읽는다.
- 입력 파일은 config의 `input` 항목에 지정된 파일만 우선 사용한다.
- 프로젝트 전체에서 임의로 PDF/PPTX/이미지 파일을 검색해서 사용하지 않는다.
- 원본 `Guide/input` 파일은 수정하지 않는다.
- 모든 결과물은 `Guide/output` 폴더에 생성한다.

## 1.1 입력 PDF 분류

`Guide/input` 폴더에는 회로도 PDF뿐 아니라 연동 장비 매뉴얼과 데이터시트를 함께 넣을 수 있다.

허용 입력 예:

- 오토샘플러 회로도 PDF
- 스텝모터 드라이버 매뉴얼
- 센서 데이터시트
- 펌프, 밸브, 램프 사양서
- 로드셀 또는 중량 모듈 연결 자료
- 커넥터, 하네스, 케이블 사양서
- 현장 배선 사진 또는 참고 이미지

단, Codex가 실제로 참고해야 하는 파일은 반드시 `00_WIRING_GUIDE_CONFIG.yaml`의 `input.schematic_pdf` 또는 `input.equipment_manuals`에 명시한다.

명시되지 않은 PDF는 자동으로 해석하거나 근거로 사용하지 않는다.

## 2. 버전 관리 규칙

- 최종 산출물 파일명에는 반드시 `_Vxxx` 형식의 버전을 붙인다.
- 버전 값은 `00_WIRING_GUIDE_CONFIG.yaml`의 `document.version` 값을 기준으로 한다.
- 산출물 기본명은 `input.schematic_pdf`의 파일명에서 확장자를 뺀 값을 기준으로 한다.
- 파일명에 공백이 있으면 `_`로 바꾸고, Windows 파일명에 사용할 수 없는 문자는 제거한다.
- 예: `input.schematic_pdf = ../input/오토샘플러 회로도.pdf`, `document.version = V004`이면 최종 PPTX는 `WiringGuide_오토샘플러_회로도_V004.pptx` 형식이어야 한다.
- Report MD는 같은 기본명 뒤에 `_Report_Vxxx`를 붙인다.
- Preview 폴더는 `preview_{schematic_name}_Vxxx` 형식을 사용한다.
- Report MD, preview 폴더 등 보조 산출물도 같은 버전을 포함한다.
- 지시서나 문서 규칙이 변경되면 `04_VERSION_HISTORY.md`에 변경 이력을 추가한다.
- 동일 버전의 결과물을 다시 만들 때 기존 파일을 덮어쓸 수 없으면 `_edited`, `_edited_2` 순서로 저장 가능한 파일명을 사용한다.

## 3. 버전 증가 기준

| 변경 유형 | 기준 |
|---|---|
| patch | 오탈자, 문구, 레이아웃, 이미지 위치 등 문서 품질 수정 |
| minor | 배선 규칙, 체크리스트, 회로 블록, 입력 자료 항목 추가 |
| major | 문서 구조, 출력 형식, 적용 프로젝트, 작업 방식 변경 |

현재 파일명 규칙은 `V001`, `V002`, `V003`, `V004`처럼 3자리 숫자를 사용한다.

## 4. 안내서 구성

기본 안내서는 아래 흐름을 따른다.

1. 표지
2. 전체 배선 흐름
3. PCB 배선 공통 규칙
4. 전원부 배선 방법
5. MCU 및 기준 신호 배선
6. UART / RS232 / RS485 배선
7. Digital Input 배선
8. Digital Output 배선
9. Analog / 센서 입력 배선
10. Temperature / Weight 배선
11. 배선 완료 체크리스트

필요 시 회로도 변경, 부품 변경, 하네스 기준 추가에 따라 슬라이드를 추가할 수 있다.

## 5. 공통 배선 원칙

- 전원 입력과 GND 기준 경로를 먼저 확인한다.
- DC/DC, 레귤레이터, 입력 커패시터 주변 배선은 짧고 굵게 작성한다.
- GND는 가능한 넓은 Copper Zone을 사용하고 끊긴 귀환 경로가 없는지 확인한다.
- DO 부하선, 펌프, 밸브, 램프 배선은 아날로그/중량/온도 신호선과 물리적으로 분리한다.
- 스위칭 전원 노드 아래로 민감한 신호선을 지나가게 하지 않는다.
- UART TX/RX는 상대 장치 기준 교차 여부를 확인한다.
- RS485 A/B 극성은 커넥터와 하네스 기준으로 확인한다.
- SPI 공유선은 Temp/Weight 모듈과 연결되므로 과도한 분기 길이를 피한다.

## 6. 블록별 필수 포함 내용

### Power

- 입력 전압: DC+12V 또는 DC+24V
- 출력 전압: 12V, 5V, 3.3V
- CHASSIS_GND와 회로 GND 연결 기준
- 전원선 폭과 케이블 굵기는 부하 전류 확인 후 확정한다.

### MCU

- STM32, RTC, LED, Program Downloader
- STEP/DIR/ENABLE/FAULT 등 스텝모터 제어 신호
- SPI1_SCLK, SPI1_MOSI, SPI1_MISO 공유선

### UART / RS232 / RS485

- UART1-RS485 Step Motor Driver
- UART4/5-RS232 AUX1, AUX2
- UART3-TTL NFC
- TX/RX 교차, RS485 A/B 극성 확인

### Digital Input

- HOME_POINT1/2
- HOSE_LIQUID, HOSE_LIQUID_NH
- SM_IN_POSITION, SM_ALARM, SM_HOMING_COMPLETE
- TUBE1_H, TUBE2_H
- 센서 전원 전압과 출력 방식 확인

### Digital Output

- SM_ENABLE
- SM_HOME_SENSOR
- SM_QUICK_STOP
- UV_LAMP
- INSIDE_LAMP
- PERISTALTIC_PUMP
- AIR_PUMP
- AIR_VALVE
- 부하 전류와 COM 전원/GND 공통선 용량 확인

### Analog / 센서 입력

- 수위 센서 XKC-Y26S-PNP
- 튜브 감지 센서 GP2Y0A41SK0F
- 센서 색상과 신호 의미를 표기한다.

### Temperature / Weight

- MAX31865 계열 온도 측정 회로
- HX711 또는 ADS1262 계열 중량 측정 회로
- 로드셀 V+, V-, S+, S- 색상 기준
- 저잡음 배선 기준

## 7. 추가 확인 필요 항목 표시

정보가 확정되지 않은 항목은 추정으로 쓰지 않는다.

아래 항목은 안내서에 `추가 확인 필요`로 명시한다.

- 각 부하의 실제 소비전류
- 케이블 굵기 또는 AWG
- 커넥터 정격 전류
- 하네스 최종 색상표
- 제조/검사 현장용 계측 기준

## 8. Report MD

Report에는 다음 정보를 기록한다.

- 입력 PDF 경로
- 입력 장비 매뉴얼/데이터시트 경로
- 입력 KiCad 파일 경로
- 출력 PPTX 경로
- 문서 버전
- 사용한 회로 블록
- 생성 슬라이드 수
- 추가 확인 필요 항목
- 검증 결과
