# Wiring Guide 실행기

## 기본 실행

`make_wiring_guide.cmd`를 더블클릭하거나 명령 프롬프트에서 실행합니다.

```cmd
Guide\tools\make_wiring_guide.cmd
```

EXE로 패키징한 뒤에는 다음 파일을 실행합니다.

```cmd
Guide\tools\make_wiring_guide.exe
```

## 버전 증가 생성

현재 config의 `document.version`을 1 증가시켜 생성합니다.

```cmd
Guide\tools\make_wiring_guide.cmd --bump
```

## 특정 버전 생성

```cmd
Guide\tools\make_wiring_guide.cmd --version V005
```

## 미리보기 없이 생성

PowerPoint가 없는 PC에서는 preview 생성을 건너뛸 수 있습니다.

```cmd
Guide\tools\make_wiring_guide.cmd --no-preview
```

## 동작 기준

- `Guide/codex_work_instruction/00_WIRING_GUIDE_CONFIG.yaml`을 읽습니다.
- `input.schematic_pdf` 파일명에서 확장자를 뺀 값을 산출물 기본명으로 사용합니다.
- 공백은 `_`로 바꿉니다.
- 결과물은 `Guide/output`에 생성합니다.
- 템플릿은 `Guide/templates/WiringGuide_Template.pptx`를 사용합니다.
- EXE는 `Guide/tools` 폴더 안에 두고 실행합니다.

예:

```text
오토샘플러 회로도.pdf
-> WiringGuide_오토샘플러_회로도_V004.pptx
-> WiringGuide_오토샘플러_회로도_Report_V004.md
-> preview_오토샘플러_회로도_V004
```

## EXE 빌드

PyInstaller가 설치된 PC에서 다음 파일을 실행합니다.

```cmd
Guide\tools\build_exe.cmd
```

자세한 내용은 `Guide/tools/EXE_PACKAGING.md`를 참고합니다.
