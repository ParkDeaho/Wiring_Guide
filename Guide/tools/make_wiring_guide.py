from __future__ import annotations

import argparse
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


def guide_root() -> Path:
    if getattr(sys, "frozen", False):
        tool_dir = Path(sys.executable).resolve().parent
    else:
        tool_dir = Path(__file__).resolve().parent
    if tool_dir.name.lower() == "tools":
        return tool_dir.parent
    return tool_dir


ROOT = guide_root()
CONFIG_PATH = ROOT / "codex_work_instruction" / "00_WIRING_GUIDE_CONFIG.yaml"
TEMPLATE_PATH = ROOT / "templates" / "WiringGuide_Template.pptx"


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def write_text(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8", newline="\n")


def scalar_value(text: str, section: str, key: str) -> str | None:
    in_section = False
    for line in text.splitlines():
        if re.match(r"^[A-Za-z_][\w-]*:\s*$", line):
            in_section = line.strip() == f"{section}:"
            continue
        if in_section:
            match = re.match(rf"^\s+{re.escape(key)}:\s*(.+?)\s*$", line)
            if match:
                return match.group(1).strip().strip('"').strip("'")
    return None


def list_values(text: str, section: str, key: str) -> list[str]:
    lines = text.splitlines()
    in_section = False
    in_list = False
    values: list[str] = []
    for line in lines:
        if re.match(r"^[A-Za-z_][\w-]*:\s*$", line):
            if in_list:
                break
            in_section = line.strip() == f"{section}:"
            continue
        if in_section and re.match(rf"^\s+{re.escape(key)}:\s*$", line):
            in_list = True
            continue
        if in_list:
            item = re.match(r"^\s+-\s+(.+?)\s*$", line)
            if item:
                values.append(item.group(1).strip().strip('"').strip("'"))
                continue
            if line.strip() and not line.startswith(" "):
                break
    return values


def sanitize_name(name: str) -> str:
    name = re.sub(r"[<>:\"/\\|?*]", "", name)
    name = re.sub(r"\s+", "_", name.strip())
    name = re.sub(r"_+", "_", name)
    return name.strip("._") or "schematic"


def next_version(version: str) -> str:
    match = re.fullmatch(r"V(\d{3})", version)
    if not match:
        raise ValueError(f"Unsupported version format: {version}")
    return f"V{int(match.group(1)) + 1:03d}"


def unique_path(path: Path) -> Path:
    if not path.exists():
        return path
    stem = path.stem
    suffix = path.suffix
    parent = path.parent
    candidate = parent / f"{stem}_edited{suffix}"
    if not candidate.exists():
        return candidate
    index = 2
    while True:
        candidate = parent / f"{stem}_edited_{index}{suffix}"
        if not candidate.exists():
            return candidate
        index += 1


def update_config(config_text: str, version: str, final_pptx: Path, report_md: Path, preview_dir: Path) -> str:
    lines = config_text.splitlines()
    current_section = None
    out: list[str] = []
    for line in lines:
        section_match = re.match(r"^([A-Za-z_][\w-]*):\s*$", line)
        if section_match:
            current_section = section_match.group(1)
            out.append(line)
            continue

        if current_section == "document" and re.match(r"^\s+version:\s*", line):
            out.append(f"  version: {version}")
        elif current_section == "versioning" and re.match(r"^\s+current_version:\s*", line):
            out.append(f"  current_version: {version}")
        elif current_section == "output" and re.match(r"^\s+final_pptx:\s*", line):
            out.append(f"  final_pptx: ../output/{final_pptx.name}")
        elif current_section == "output" and re.match(r"^\s+report_md:\s*", line):
            out.append(f"  report_md: ../output/{report_md.name}")
        elif current_section == "output" and re.match(r"^\s+preview_dir:\s*", line):
            out.append(f"  preview_dir: ../output/{preview_dir.name}")
        else:
            out.append(line)
    return "\n".join(out) + "\n"


def replace_pptx_text(template: Path, destination: Path, version: str, final_name: str, report_name: str, preview_name: str) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    old_name_patterns = [
        r"WiringGuide_[^<\n\r]*?_V\d{3}\.pptx",
        r"WiringGuide_[^<\n\r]*?_Report_V\d{3}\.md",
        r"preview_[^<\n\r]*?_V\d{3}",
        r"preview_V\d{3}",
    ]
    with ZipFile(template, "r") as zin, ZipFile(destination, "w", ZIP_DEFLATED) as zout:
        for info in zin.infolist():
            data = zin.read(info.filename)
            if info.filename.endswith((".xml", ".rels")):
                text = data.decode("utf-8")
                text = re.sub(r"V\d{3}", version, text)
                text = re.sub(old_name_patterns[0], final_name, text)
                text = re.sub(old_name_patterns[1], report_name, text)
                text = re.sub(old_name_patterns[2], preview_name, text)
                text = re.sub(old_name_patterns[3], preview_name, text)
                data = text.encode("utf-8")
            zout.writestr(info, data)


def pptx_slide_count(path: Path) -> int:
    with ZipFile(path) as zf:
        return len([name for name in zf.namelist() if re.fullmatch(r"ppt/slides/slide\d+\.xml", name)])


def export_preview_with_powerpoint(pptx: Path, preview_dir: Path) -> bool:
    preview_dir.mkdir(parents=True, exist_ok=True)
    script = f"""
$ErrorActionPreference = 'Stop'
$pptPath = [System.IO.Path]::GetFullPath('{str(pptx)}')
$outDir = [System.IO.Path]::GetFullPath('{str(preview_dir)}')
New-Item -ItemType Directory -Force -Path $outDir | Out-Null
$ppt = New-Object -ComObject PowerPoint.Application
$presentation = $ppt.Presentations.Open($pptPath, $true, $false, $false)
$presentation.Export($outDir, 'PNG', 1280, 720)
$presentation.Close()
$ppt.Quit()
[System.Runtime.Interopservices.Marshal]::ReleaseComObject($presentation) | Out-Null
[System.Runtime.Interopservices.Marshal]::ReleaseComObject($ppt) | Out-Null
"""
    completed = subprocess.run(
        ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", script],
        cwd=str(ROOT),
        text=True,
        capture_output=True,
    )
    if completed.returncode != 0:
        print("PowerPoint preview export skipped or failed.")
        print(completed.stderr.strip())
        return False
    return True


def create_contact_sheet(preview_dir: Path) -> bool:
    try:
        from PIL import Image, ImageDraw
    except Exception:
        print("Pillow is not installed. Contact sheet skipped.")
        return False

    files = sorted(
        [p for p in preview_dir.glob("*.PNG") if p.name.lower() != "slides-contact-sheet.png"],
        key=lambda p: int("".join(ch for ch in p.stem if ch.isdigit()) or "0"),
    )
    if not files:
        return False

    thumb_w, thumb_h = 480, 270
    label_h = 28
    cols = 2
    rows = (len(files) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * thumb_w, rows * (thumb_h + label_h)), "white")
    draw = ImageDraw.Draw(sheet)
    for idx, path in enumerate(files, start=1):
        img = Image.open(path).convert("RGB")
        img.thumbnail((thumb_w, thumb_h), Image.LANCZOS)
        x = ((idx - 1) % cols) * thumb_w
        y = ((idx - 1) // cols) * (thumb_h + label_h)
        sheet.paste(img, (x + (thumb_w - img.width) // 2, y))
        draw.text((x + 8, y + thumb_h + 6), f"slide-{idx:02d}", fill=(0, 0, 0))
    sheet.save(preview_dir / "slides-contact-sheet.png")
    return True


def write_report(
    path: Path,
    version: str,
    schematic_pdf: Path,
    manuals: list[str],
    final_pptx: Path,
    preview_dir: Path,
    slide_count: int,
    preview_ok: bool,
) -> None:
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    manual_lines = "\n".join(f"- `{item}`" for item in manuals) if manuals else "- 없음"
    report = f"""# WiringGuide {sanitize_name(schematic_pdf.stem)} Report {version}

## 결과

- 생성 일시: {now}
- 문서 버전: {version}
- 산출물 기본명 기준: `{schematic_pdf.as_posix()}`
- 출력 PPTX: `{final_pptx.as_posix()}`
- 생성 슬라이드 수: {slide_count}
- Preview 폴더: `{preview_dir.as_posix()}`

## 사용 입력 파일

- `{schematic_pdf.as_posix()}`

## 사용 연동 장비 매뉴얼/데이터시트

{manual_lines}

## 반영 내용

- 산출물 파일명을 회로도 PDF 파일명 기준으로 생성함
- 문서 버전 `{version}` 적용
- `Guide/templates/WiringGuide_Template.pptx` 템플릿 기준으로 PPTX 생성

## 추가 확인 필요

- 각 부하의 실제 소비전류
- 케이블 굵기 또는 AWG 기준
- 커넥터 정격 전류
- 최종 하네스 색상표
- 제조/검사 현장용 계측 기준

## 검증

- PPTX 내부 슬라이드 수 {slide_count}개 확인
- 파일명 버전 규칙 `_{version}` 적용 확인
- PowerPoint 렌더링 preview 생성: {"성공" if preview_ok else "실패 또는 건너뜀"}
"""
    write_text(path, report)


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a wiring guide PPTX using the schematic PDF filename and version.")
    parser.add_argument("--config", default=str(CONFIG_PATH), help="Path to 00_WIRING_GUIDE_CONFIG.yaml")
    parser.add_argument("--template", default=str(TEMPLATE_PATH), help="Template PPTX path")
    parser.add_argument("--version", help="Use an explicit version, for example V005")
    parser.add_argument("--bump", action="store_true", help="Increment config document.version by one")
    parser.add_argument("--no-preview", action="store_true", help="Skip PowerPoint PNG preview export")
    parser.add_argument("--allow-overwrite", action="store_true", help="Overwrite output files for the same version")
    args = parser.parse_args()

    config_path = Path(args.config).resolve()
    template = Path(args.template).resolve()
    if not config_path.exists():
        print(f"Config not found: {config_path}")
        return 1
    if not template.exists():
        print(f"Template not found: {template}")
        return 1

    config_text = read_text(config_path)
    current_version = scalar_value(config_text, "document", "version") or scalar_value(config_text, "versioning", "current_version")
    if not current_version:
        print("document.version was not found in config.")
        return 1

    version = args.version or (next_version(current_version) if args.bump else current_version)
    if not re.fullmatch(r"V\d{3}", version):
        print(f"Version must use Vxxx format: {version}")
        return 1

    schematic_raw = scalar_value(config_text, "input", "schematic_pdf")
    if not schematic_raw:
        print("input.schematic_pdf was not found in config.")
        return 1

    schematic_pdf = (config_path.parent / schematic_raw).resolve()
    schematic_name = sanitize_name(schematic_pdf.stem)
    output_dir = ROOT / "output"
    final_pptx = output_dir / f"WiringGuide_{schematic_name}_{version}.pptx"
    report_md = output_dir / f"WiringGuide_{schematic_name}_Report_{version}.md"
    preview_dir = output_dir / f"preview_{schematic_name}_{version}"

    if not args.allow_overwrite:
        final_pptx = unique_path(final_pptx)
        report_md = unique_path(report_md)
        if preview_dir.exists():
            preview_dir = unique_path(preview_dir)

    replace_pptx_text(template, final_pptx, version, final_pptx.name, report_md.name, preview_dir.name)
    slide_count = pptx_slide_count(final_pptx)

    preview_ok = False
    if not args.no_preview:
        preview_ok = export_preview_with_powerpoint(final_pptx, preview_dir)
        if preview_ok:
            create_contact_sheet(preview_dir)

    manuals = list_values(config_text, "input", "equipment_manuals")
    write_report(report_md, version, schematic_pdf, manuals, final_pptx, preview_dir, slide_count, preview_ok)

    updated_config = update_config(config_text, version, final_pptx, report_md, preview_dir)
    write_text(config_path, updated_config)

    print("Wiring guide created.")
    print(f"PPTX: {final_pptx}")
    print(f"Report: {report_md}")
    print(f"Preview: {preview_dir}")
    print(f"Version: {version}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
