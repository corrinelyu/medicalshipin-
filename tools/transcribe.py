#!/usr/bin/env python3
"""Transcribe audio/video files with faster-whisper for n_medical."""

from __future__ import annotations

import argparse
from pathlib import Path

from faster_whisper import WhisperModel


def format_ts(seconds: float, comma: bool = False) -> str:
    millis = int(round(seconds * 1000))
    hours, rem = divmod(millis, 3_600_000)
    minutes, rem = divmod(rem, 60_000)
    secs, ms = divmod(rem, 1000)
    sep = "," if comma else "."
    return f"{hours:02}:{minutes:02}:{secs:02}{sep}{ms:03}"


def write_srt(segments, path: Path) -> None:
    with path.open("w", encoding="utf-8") as f:
        for i, seg in enumerate(segments, 1):
            f.write(f"{i}\n")
            f.write(f"{format_ts(seg.start, True)} --> {format_ts(seg.end, True)}\n")
            f.write(f"{seg.text.strip()}\n\n")


def write_markdown(segments, path: Path, source: Path, model: str, language: str | None) -> None:
    with path.open("w", encoding="utf-8") as f:
        f.write(f"# 视频转录稿：{source.stem}\n\n")
        f.write("## 元数据\n\n")
        f.write(f"- 源文件：{source}\n")
        f.write(f"- ASR 工具：faster-whisper\n")
        f.write(f"- 模型：{model}\n")
        f.write(f"- 语言：{language or 'auto'}\n")
        f.write("- 是否需人工核查：是\n\n")
        f.write("## 分段转录\n\n")
        for seg in segments:
            f.write(f"### {format_ts(seg.start)} - {format_ts(seg.end)}\n\n")
            f.write(f"{seg.text.strip()}\n\n")
            f.write("疑似错误：\n- \n\n")
            f.write("关键术语：\n- \n\n")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("input", help="Audio or video file to transcribe")
    parser.add_argument("--model", default="medium", help="Whisper model, e.g. medium or large-v3")
    parser.add_argument("--language", default="zh", help="Language code, default zh; use auto for detection")
    parser.add_argument("--device", default="cpu", help="cpu or cuda")
    parser.add_argument("--compute-type", default="int8", help="int8 for CPU; float16 for CUDA")
    parser.add_argument("--output-dir", default="outputs/asr", help="Output directory")
    parser.add_argument("--beam-size", type=int, default=5)
    parser.add_argument("--cpu-threads", type=int, default=0, help="CPU threads for faster-whisper; 0 uses library default")
    parser.add_argument("--num-workers", type=int, default=1, help="Number of workers for faster-whisper")
    parser.add_argument("--vad-filter", action="store_true", help="Enable VAD to skip non-speech segments")
    parser.add_argument("--condition-on-previous-text", action="store_true", help="Condition decoding on previous text")
    parser.add_argument("--temperature", type=float, default=0.0)
    args = parser.parse_args()

    source = Path(args.input).expanduser().resolve()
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

    model = WhisperModel(args.model, **model_kwargs)
    segment_iter, info = model.transcribe(
        source.as_posix(),
        language=language,
        beam_size=args.beam_size,
        vad_filter=args.vad_filter,
        condition_on_previous_text=args.condition_on_previous_text,
        temperature=args.temperature,
    )
    segments = list(segment_iter)

    base = out_dir / source.stem
    write_srt(segments, base.with_suffix(".srt"))
    write_markdown(segments, base.with_suffix(".md"), source, args.model, language or info.language)

    print(f"Detected language: {info.language} ({info.language_probability:.2f})")
    print(f"Wrote: {base.with_suffix('.srt')}")
    print(f"Wrote: {base.with_suffix('.md')}")


if __name__ == "__main__":
    main()
