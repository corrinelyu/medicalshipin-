#!/usr/bin/env python3
"""Batch transcribe segmented audio files with one faster-whisper model load."""

from __future__ import annotations

import argparse
from pathlib import Path

from faster_whisper import WhisperModel

from transcribe import format_ts, write_markdown, write_srt


def parse_ts(value: str) -> int:
    hms, ms = value.split(",")
    h, m, s = map(int, hms.split(":"))
    return (h * 3600 + m * 60 + s) * 1000 + int(ms)


def shift_ts(value: str, offset_ms: int) -> str:
    millis = parse_ts(value) + offset_ms
    hours, rem = divmod(millis, 3_600_000)
    minutes, rem = divmod(rem, 60_000)
    secs, ms = divmod(rem, 1000)
    return f"{hours:02}:{minutes:02}:{secs:02},{ms:03}"


def append_srt_blocks(path: Path, out, start_index: int, offset_ms: int) -> int:
    index = start_index
    blocks = path.read_text(encoding="utf-8").strip().split("\n\n")
    for block in blocks:
        lines = block.splitlines()
        if len(lines) < 3 or "-->" not in lines[1]:
            continue
        start, end = [part.strip() for part in lines[1].split("-->")]
        out.write(f"{index}\n")
        out.write(f"{shift_ts(start, offset_ms)} --> {shift_ts(end, offset_ms)}\n")
        out.write("\n".join(lines[2:]).strip() + "\n\n")
        index += 1
    return index


def markdown_body(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    marker = "## 分段转录\n\n"
    return text.split(marker, 1)[1] if marker in text else text


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("inputs", nargs="+", help="Audio/video files to transcribe in order")
    parser.add_argument("--model", default="models/faster-whisper-medium")
    parser.add_argument("--language", default="zh")
    parser.add_argument("--device", default="cpu")
    parser.add_argument("--compute-type", default="int8")
    parser.add_argument("--output-dir", default="outputs/asr")
    parser.add_argument("--beam-size", type=int, default=1)
    parser.add_argument("--cpu-threads", type=int, default=2)
    parser.add_argument("--num-workers", type=int, default=1)
    parser.add_argument("--vad-filter", action="store_true")
    parser.add_argument("--condition-on-previous-text", action="store_true")
    parser.add_argument("--temperature", type=float, default=0.0)
    parser.add_argument("--skip-existing", action="store_true")
    parser.add_argument("--segment-seconds", type=float, default=60.0)
    parser.add_argument("--merged-md", help="Optional merged Markdown output path")
    parser.add_argument("--merged-srt", help="Optional merged SRT output path")
    parser.add_argument("--source-label", help="Original source label for merged Markdown metadata")
    args = parser.parse_args()

    inputs = [Path(item).expanduser().resolve() for item in args.inputs]
    out_dir = Path(args.output_dir).expanduser()
    out_dir.mkdir(parents=True, exist_ok=True)

    language = None if args.language == "auto" else args.language
    model_kwargs = {
        "device": args.device,
        "compute_type": args.compute_type,
        "num_workers": args.num_workers,
    }
    if args.cpu_threads > 0:
        model_kwargs["cpu_threads"] = args.cpu_threads

    print(f"Loading model once: {args.model}", flush=True)
    model = WhisperModel(args.model, **model_kwargs)
    print(f"Loaded model. Files: {len(inputs)}", flush=True)

    written_md: list[Path] = []
    written_srt: list[Path] = []
    detected_language = language

    for idx, source in enumerate(inputs):
        base = out_dir / source.stem
        md_path = base.with_suffix(".md")
        srt_path = base.with_suffix(".srt")
        if args.skip_existing and md_path.exists() and srt_path.exists():
            print(f"SKIP {idx + 1}/{len(inputs)} {source}", flush=True)
            written_md.append(md_path)
            written_srt.append(srt_path)
            continue

        print(f"TRANSCRIBE {idx + 1}/{len(inputs)} {source}", flush=True)
        segment_iter, info = model.transcribe(
            source.as_posix(),
            language=language,
            beam_size=args.beam_size,
            vad_filter=args.vad_filter,
            condition_on_previous_text=args.condition_on_previous_text,
            temperature=args.temperature,
        )
        segments = list(segment_iter)
        detected_language = language or info.language
        write_srt(segments, srt_path)
        write_markdown(segments, md_path, source, args.model, detected_language)
        written_md.append(md_path)
        written_srt.append(srt_path)
        print(f"WROTE {md_path}", flush=True)

    if args.merged_md:
        merged_md = Path(args.merged_md).expanduser()
        merged_md.parent.mkdir(parents=True, exist_ok=True)
        with merged_md.open("w", encoding="utf-8") as out:
            out.write(f"# 视频转录稿：{merged_md.stem}\n\n")
            out.write("## 元数据\n\n")
            out.write(f"- 源文件：{args.source_label or 'segmented inputs'}\n")
            out.write("- ASR 工具：faster-whisper\n")
            out.write(f"- 模型：`{args.model}`\n")
            out.write(f"- 语言：{detected_language or 'auto'}\n")
            out.write(f"- 分段数：{len(written_md)}\n")
            out.write("- 是否需人工核查：是\n\n")
            out.write("## 分段转录\n\n")
            for idx, path in enumerate(written_md):
                minute = args.segment_seconds * idx / 60
                out.write(f"## 片段 {idx:04d}，约 {minute:05.2f} 分钟起\n\n")
                out.write(markdown_body(path).strip() + "\n\n")
        print(f"MERGED_MD {merged_md}", flush=True)

    if args.merged_srt:
        merged_srt = Path(args.merged_srt).expanduser()
        merged_srt.parent.mkdir(parents=True, exist_ok=True)
        next_index = 1
        with merged_srt.open("w", encoding="utf-8") as out:
            for idx, path in enumerate(written_srt):
                offset_ms = int(round(args.segment_seconds * 1000 * idx))
                next_index = append_srt_blocks(path, out, next_index, offset_ms)
        print(f"MERGED_SRT {merged_srt}", flush=True)


if __name__ == "__main__":
    main()
