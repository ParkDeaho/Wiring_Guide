# EXE 패키징 구조

## 목표

`Guide/tools/make_wiring_guide.py`를 Windows 단일 실행 파일로 패키징합니다.

생성 위치:

```text
Guide/tools/make_wiring_guide.exe
```

실행 파일은 `Guide/tools` 폴더 안에 있어야 합니다. 그래야 아래 폴더를 상대 경로로 찾을 수 있습니다.

```text
Guide/
  codex_work_instruction/
  input/
  output/
  templates/
  tools/
    make_wiring_guide.exe
```

## 빌드 방법

1. Python 3.10 이상을 준비합니다.
2. PyInstaller와 Pillow를 설치합니다.

```cmd
python -m pip install -r Guide\tools\requirements-build.txt
```

3. 빌드 파일을 실행합니다.

```cmd
Guide\tools\build_exe.cmd
```

## 실행 방법

```cmd
Guide\tools\make_wiring_guide.exe
```

버전 증가:

```cmd
Guide\tools\make_wiring_guide.exe --bump
```

특정 버전:

```cmd
Guide\tools\make_wiring_guide.exe --version V005
```

미리보기 없이 생성:

```cmd
Guide\tools\make_wiring_guide.exe --no-preview
```

## 포함하지 않는 파일

EXE 안에는 `input`, `output`, `templates`, `codex_work_instruction` 폴더를 넣지 않습니다. 이 파일들은 프로젝트마다 바뀌므로 외부 폴더로 유지합니다.

## 배포할 때 필요한 파일

최소 배포 구성:

```text
Guide/
  codex_work_instruction/00_WIRING_GUIDE_CONFIG.yaml
  input/
  output/
  templates/WiringGuide_Template.pptx
  tools/make_wiring_guide.exe
```

PowerPoint가 설치된 PC에서는 preview PNG가 자동 생성됩니다. PowerPoint가 없으면 `--no-preview` 옵션으로 PPTX와 Report만 생성할 수 있습니다.
