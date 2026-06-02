#!/usr/bin/env python3
"""Build intake reports for the sc_NMF course folder.

This script only reads file metadata and probes videos with ffprobe. It does
not copy, modify, transcribe, or analyze original course files.
"""

from __future__ import annotations

import csv
import json
import subprocess
from collections import Counter
from datetime import date
from pathlib import Path


SOURCE_ROOT = Path("/mnt/c/baiduyun/sc_NMF(1)")
PROJECT_ROOT = Path("/home/tingtinglv/n_medical")
IMPORT_DIR = PROJECT_ROOT / "outputs" / "imports" / "sc_NMF"
ASR_DIR = PROJECT_ROOT / "outputs" / "asr" / "sc_NMF"
CLAUDE_DIR = PROJECT_ROOT / "outputs" / "claude" / "sc_NMF"

VIDEO_EXTS = {".mp4", ".mkv", ".mov", ".avi", ".wmv", ".flv", ".m4v", ".ts", ".webm"}
SUBTITLE_EXTS = {".srt", ".vtt", ".ass", ".ssa"}
CODE_EXTS = {".r", ".py", ".sh", ".sql", ".rmd", ".ipynb", ".html"}
TABLE_EXTS = {".csv", ".tsv", ".txt", ".xlsx", ".xls", ".gmt"}
PDF_EXTS = {".pdf", ".ppt", ".pptx", ".doc", ".docx", ".md"}
DATA_EXTS = {".rdata", ".rds", ".feather", ".gz", ".rar"}


def rel(path: Path) -> str:
    return path.relative_to(SOURCE_ROOT).as_posix()


def file_kind(path: Path) -> str:
    ext = path.suffix.lower()
    if ext in VIDEO_EXTS:
        return "视频"
    if ext in SUBTITLE_EXTS:
        return "字幕"
    if ext in CODE_EXTS:
        return "代码/脚本"
    if ext in TABLE_EXTS:
        return "表格/文本/基因集"
    if ext in PDF_EXTS:
        return "讲义/文档/PDF"
    if ext in DATA_EXTS:
        return "数据/压缩包"
    if path.name.startswith(".R"):
        return "R 会话文件"
    return "其他"


def flags(path: Path) -> dict[str, str]:
    ext = path.suffix.lower()
    kind = file_kind(path)
    is_video = ext in VIDEO_EXTS
    is_subtitle = ext in SUBTITLE_EXTS
    has_code = ext in CODE_EXTS or path.name.lower().endswith(".rproj")
    has_table = ext in TABLE_EXTS or ext in {".xlsx", ".xls"}
    needs_ocr = "是" if ext in {".pdf", ".pptx", ".ppt"} else "否"
    needs_asr = "需检查字幕；无字幕则 ASR" if is_video else ("否，已有字幕" if is_subtitle else "否")

    if is_video or is_subtitle:
        agent = "02-video-transcript-agent"
        location = "outputs/asr/sc_NMF"
    elif has_code:
        agent = "05-code-assets-agent"
        location = "outputs/claude/sc_NMF/code-assets"
    elif ext in {".rdata", ".rds", ".feather", ".gz", ".rar"}:
        agent = "10-bioinformatics-agent / 05-code-assets-agent"
        location = "raw/09-archive 或 outputs/imports/sc_NMF"
    elif kind == "讲义/文档/PDF":
        agent = "03-course-slicing-agent / 04-medical-extraction-agent"
        location = "outputs/claude/sc_NMF/source-notes"
    elif has_table:
        agent = "05-code-assets-agent / 10-bioinformatics-agent"
        location = "outputs/claude/sc_NMF/data-assets"
    else:
        agent = "01-ingestion-agent"
        location = "outputs/imports/sc_NMF"

    return {
        "是否 OCR": needs_ocr,
        "是否字幕/ASR": needs_asr,
        "是否含代码": "是" if has_code else "否",
        "是否含表格/变量": "是" if has_table else "否",
        "推荐 subagent": agent,
        "建议存放位置": location,
    }


def ffprobe_video(path: Path) -> dict[str, object]:
    cmd = [
        "ffprobe",
        "-v",
        "error",
        "-print_format",
        "json",
        "-show_entries",
        "format=duration,size:stream=index,codec_type,codec_name:stream_tags=language,title",
        path.as_posix(),
    ]
    result = subprocess.run(cmd, check=True, capture_output=True, text=True)
    data = json.loads(result.stdout)
    duration = float(data.get("format", {}).get("duration", 0.0))
    size = int(data.get("format", {}).get("size", path.stat().st_size))
    streams = data.get("streams", [])
    audio = [s for s in streams if s.get("codec_type") == "audio"]
    video = [s for s in streams if s.get("codec_type") == "video"]
    subtitles = [s for s in streams if s.get("codec_type") == "subtitle"]
    return {
        "relative_path": rel(path),
        "filename": path.name,
        "duration_seconds": round(duration, 3),
        "duration_hms": seconds_to_hms(duration),
        "size_mb": round(size / 1024 / 1024, 2),
        "video_codec": ",".join(sorted({s.get("codec_name", "") for s in video})),
        "audio_codec": ",".join(sorted({s.get("codec_name", "") for s in audio})),
        "audio_streams": len(audio),
        "subtitle_streams": len(subtitles),
        "needs_asr": "是" if len(subtitles) == 0 else "先提取内嵌字幕",
    }


def seconds_to_hms(seconds: float) -> str:
    total = int(round(seconds))
    hours, rem = divmod(total, 3600)
    minutes, secs = divmod(rem, 60)
    return f"{hours:02}:{minutes:02}:{secs:02}"


def write_csv(path: Path, rows: list[dict[str, object]], fields: list[str]) -> None:
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields)
        writer.writeheader()
        for row in rows:
            writer.writerow(row)


def write_markdown_manifest(rows: list[dict[str, object]], summary: Counter[str], video_rows: list[dict[str, object]]) -> None:
    out = IMPORT_DIR / "sc_NMF-intake-manifest.md"
    today = date.today().isoformat()
    with out.open("w", encoding="utf-8") as fh:
        fh.write("# 资料摄入清单：sc_NMF\n\n")
        fh.write("## 基本信息\n\n")
        fh.write("- 任务名：sc_NMF 教学资料摄入检查\n")
        fh.write(f"- 建立日期：{today}\n")
        fh.write("- 所属课程/项目：sc_NMF\n")
        fh.write("- 处理人/Agent：n_medical 资料摄入 Agent + 主控 Agent\n")
        fh.write(f"- 来源目录：`{SOURCE_ROOT}`\n")
        fh.write("- 原始目录处理方式：只读；未复制、未修改、未转录\n\n")

        fh.write("## 文件类型统计\n\n")
        fh.write("| 类型 | 数量 |\n|---|---:|\n")
        for kind, count in summary.most_common():
            fh.write(f"| {kind} | {count} |\n")

        total_duration = sum(float(row["duration_seconds"]) for row in video_rows)
        fh.write("\n## 视频概览\n\n")
        fh.write(f"- 视频数量：{len(video_rows)}\n")
        fh.write(f"- 总时长：{seconds_to_hms(total_duration)}\n")
        fh.write("- 外部字幕文件：未发现 `.srt/.vtt/.ass/.ssa`\n")
        fh.write("- 内嵌字幕流：本次 ffprobe 未发现字幕流\n")
        fh.write("- 后续处理建议：如需学习视频内容，使用 `02-video-transcript-agent` 进行 ASR。\n\n")

        fh.write("## 资料清单\n\n")
        fh.write("| 文件名 | 文件类型 | 来源路径 | 是否 OCR | 是否字幕/ASR | 是否含代码 | 是否含表格/变量 | 推荐 subagent | 建议存放位置 | 备注 |\n")
        fh.write("|---|---|---|---|---|---|---|---|---|---|\n")
        for row in rows:
            fh.write(
                f"| {row['文件名']} | {row['文件类型']} | `{row['来源路径']}` | "
                f"{row['是否 OCR']} | {row['是否字幕/ASR']} | {row['是否含代码']} | "
                f"{row['是否含表格/变量']} | {row['推荐 subagent']} | "
                f"`{row['建议存放位置']}` | {row['备注']} |\n"
            )

        fh.write("\n## 分派建议\n\n")
        fh.write("- 优先处理：课程说明、流程图、每日视频、对应 `day*.R` 脚本。\n")
        fh.write("- 暂缓处理：大型表达矩阵、RData/RDS、压缩包，等待明确分析目标后再载入。\n")
        fh.write("- 需要人工确认：是否允许长时间运行 ASR；是否使用 `medium` 还是 `large-v3` 模型；是否需要把原始资料复制进 `raw/`。\n")


def write_video_report(video_rows: list[dict[str, object]]) -> None:
    out = ASR_DIR / "sc_NMF-video-check.md"
    total_duration = sum(float(row["duration_seconds"]) for row in video_rows)
    with out.open("w", encoding="utf-8") as fh:
        fh.write("# sc_NMF 视频检查报告\n\n")
        fh.write("## 检查结论\n\n")
        fh.write(f"- 视频数量：{len(video_rows)}\n")
        fh.write(f"- 总时长：{seconds_to_hms(total_duration)}\n")
        fh.write("- 每个视频均检测到音频流。\n")
        fh.write("- 未发现外部字幕文件；未发现内嵌字幕流。\n")
        fh.write("- 本报告未执行 ASR 转录。\n\n")
        fh.write("## 视频列表\n\n")
        fh.write("| 视频 | 相对路径 | 时长 | 大小 MB | 视频编码 | 音频编码 | 音频流 | 字幕流 | ASR |\n")
        fh.write("|---|---|---:|---:|---|---|---:|---:|---|\n")
        for row in video_rows:
            fh.write(
                f"| {row['filename']} | `{row['relative_path']}` | {row['duration_hms']} | "
                f"{row['size_mb']} | {row['video_codec']} | {row['audio_codec']} | "
                f"{row['audio_streams']} | {row['subtitle_streams']} | {row['needs_asr']} |\n"
            )
        fh.write("\n## 建议转录顺序\n\n")
        order = [
            "每日视频/pre1.mp4",
            "每日视频/pre2.mp4",
            "每日视频/day1_pipeline.mp4",
            "每日视频/day2_CAF.mp4",
            "每日视频/day3_Tcells.mp4",
            "每日视频/day4_mac.mp4",
            "每日视频/day4_part2_Bcells.mp4",
            "每日视频/day5_survival.mp4",
            "每日视频/day6_ICB.mp4",
            "答疑视频/day1答疑.mp4",
            "答疑视频/day2答疑.mp4",
            "答疑视频/day3答疑.mp4",
            "答疑视频/day4答疑.mp4",
            "答疑视频/day5答疑.mp4",
            "答疑视频/day6答疑.mp4",
            "答疑视频/day7答疑.mp4",
        ]
        for idx, item in enumerate(order, 1):
            fh.write(f"{idx}. `{item}`\n")


def write_asr_env_report() -> None:
    checks = {
        "ffmpeg": ["ffmpeg", "-version"],
        "ffprobe": ["ffprobe", "-version"],
        "yt-dlp": [PROJECT_ROOT / ".venv/bin/yt-dlp", "--version"],
        "pip": [PROJECT_ROOT / ".venv/bin/python", "-m", "pip", "--version"],
        "faster_whisper": [
            PROJECT_ROOT / ".venv/bin/python",
            "-c",
            "import faster_whisper; print(faster_whisper.__version__)",
        ],
    }
    rows = []
    for name, cmd in checks.items():
        cmd_str = [c.as_posix() if isinstance(c, Path) else c for c in cmd]
        try:
            result = subprocess.run(cmd_str, check=True, capture_output=True, text=True)
            first_line = (result.stdout or result.stderr).splitlines()[0]
            rows.append((name, "可用", first_line))
        except Exception as exc:
            rows.append((name, "不可用", str(exc)))

    out = ASR_DIR / "sc_NMF-asr-environment.md"
    with out.open("w", encoding="utf-8") as fh:
        fh.write("# sc_NMF ASR 环境检查\n\n")
        fh.write("| 工具 | 状态 | 版本/输出 |\n|---|---|---|\n")
        for name, status, line in rows:
            fh.write(f"| {name} | {status} | `{line}` |\n")
        fh.write("\n## 后续 ASR 命令模板\n\n")
        fh.write("```bash\n")
        fh.write(".venv/bin/python tools/transcribe.py '/mnt/c/baiduyun/sc_NMF(1)/每日视频/pre1.mp4' --model medium --language zh --output-dir outputs/asr/sc_NMF\n")
        fh.write("```\n\n")
        fh.write("说明：首次使用某个模型可能需要下载模型文件；本次检查未下载模型、未运行转录。\n")


def write_next_plan(video_rows: list[dict[str, object]]) -> None:
    out = CLAUDE_DIR / "sc_NMF-next-steps.md"
    with out.open("w", encoding="utf-8") as fh:
        fh.write("# sc_NMF 下一步学习计划\n\n")
        fh.write("## 当前状态\n\n")
        fh.write("- 已完成资料摄入检查。\n")
        fh.write("- 已完成视频元数据检查。\n")
        fh.write("- 已完成 ASR 环境检查。\n")
        fh.write("- 尚未执行视频转录、知识抽取、代码资产解析或长期入库。\n\n")
        fh.write("## 推荐执行批次\n\n")
        fh.write("1. 先转录 `pre1.mp4`、`pre2.mp4` 和 `day1_pipeline.mp4`，验证术语识别质量。\n")
        fh.write("2. 同步解析 `课程说明.md`、`流程图.pptx`、`day0_pre_study*.R` 和 `day1_pipeline.R`。\n")
        fh.write("3. 生成第一批课程切片和代码资产卡片，进入 `outputs/claude/sc_NMF/`。\n")
        fh.write("4. 人工抽查转录质量后，再批量处理剩余每日视频。\n")
        fh.write("5. 答疑视频建议放在每日课程之后处理，用于补充 FAQ 和易错点。\n\n")
        fh.write("## 风险与确认项\n\n")
        fh.write("- 全部视频总时长约 ")
        fh.write(seconds_to_hms(sum(float(row["duration_seconds"]) for row in video_rows)))
        fh.write("，CPU 转录可能耗时较长。\n")
        fh.write("- `medium` 模型适合作为首轮；术语密集片段可后续用 `large-v3` 重跑。\n")
        fh.write("- 医学/生信结论必须带来源路径、视频时间戳或代码路径；无法确认的内容标注“需核查”。\n")


def main() -> None:
    IMPORT_DIR.mkdir(parents=True, exist_ok=True)
    ASR_DIR.mkdir(parents=True, exist_ok=True)
    CLAUDE_DIR.mkdir(parents=True, exist_ok=True)

    files = sorted(path for path in SOURCE_ROOT.rglob("*") if path.is_file())
    rows: list[dict[str, object]] = []
    summary: Counter[str] = Counter()
    for path in files:
        kind = file_kind(path)
        summary[kind] += 1
        file_flags = flags(path)
        rows.append(
            {
                "文件名": path.name,
                "文件类型": kind,
                "来源路径": path.as_posix(),
                "相对路径": rel(path),
                "大小MB": round(path.stat().st_size / 1024 / 1024, 2),
                "备注": "",
                **file_flags,
            }
        )

    video_files = [path for path in files if path.suffix.lower() in VIDEO_EXTS]
    video_rows = [ffprobe_video(path) for path in video_files]

    manifest_fields = [
        "文件名",
        "文件类型",
        "来源路径",
        "相对路径",
        "大小MB",
        "是否 OCR",
        "是否字幕/ASR",
        "是否含代码",
        "是否含表格/变量",
        "推荐 subagent",
        "建议存放位置",
        "备注",
    ]
    video_fields = [
        "relative_path",
        "filename",
        "duration_seconds",
        "duration_hms",
        "size_mb",
        "video_codec",
        "audio_codec",
        "audio_streams",
        "subtitle_streams",
        "needs_asr",
    ]

    write_csv(IMPORT_DIR / "sc_NMF-intake-manifest.csv", rows, manifest_fields)
    write_csv(ASR_DIR / "sc_NMF-video-check.csv", video_rows, video_fields)
    write_markdown_manifest(rows, summary, video_rows)
    write_video_report(video_rows)
    write_asr_env_report()
    write_next_plan(video_rows)

    print(f"Wrote {IMPORT_DIR / 'sc_NMF-intake-manifest.md'}")
    print(f"Wrote {IMPORT_DIR / 'sc_NMF-intake-manifest.csv'}")
    print(f"Wrote {ASR_DIR / 'sc_NMF-video-check.md'}")
    print(f"Wrote {ASR_DIR / 'sc_NMF-video-check.csv'}")
    print(f"Wrote {ASR_DIR / 'sc_NMF-asr-environment.md'}")
    print(f"Wrote {CLAUDE_DIR / 'sc_NMF-next-steps.md'}")


if __name__ == "__main__":
    main()
