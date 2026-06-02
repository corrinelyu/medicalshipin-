# 视频字幕 Agent 环境设置

本文件记录“n的宝库”视频字幕 Agent 需要的本机工具和当前状态。

## 当前检测结果

检测日期：2026-05-18

| 工具 | 状态 | 用途 |
|---|---|---|
| `ffmpeg` | 已安装 | 提取音频、格式转换 |
| `ffprobe` | 已安装 | 读取视频/音频元数据 |
| `python3` | 已安装 | 运行 ASR/字幕脚本 |
| `.venv/bin/python -m pip` | 已安装 | 项目内安装 Python 工具 |
| `.venv/bin/yt-dlp` | 已安装 | 获取平台字幕、字幕列表、视频元数据 |
| `faster-whisper` | 已安装在 `.venv` | 更快的本地 ASR |
| `whisper` | 未安装 | OpenAI Whisper 命令行工具 |

## 当前能做什么

- 检查本地视频/音频信息。
- 从本地视频提取音频。
- 转换音频格式，例如 WAV/FLAC。
- 处理用户已经提供的 SRT/VTT/ASS 字幕。
- 使用 faster-whisper 进行本地 ASR。
- 使用 yt-dlp 获取平台字幕和字幕列表。

## 当前不能稳定做什么

- 未安装 `whisper` 命令行工具，但已有 `faster-whisper`，优先使用后者。
- `large-v3` 或 `medium` 模型会在第一次运行时下载，需要网络、磁盘空间和较长等待时间。

## 已安装位置

- 虚拟环境：`.venv/`
- 转录脚本：`tools/transcribe.py`
- ASR 输出：`outputs/asr/`

## 使用方法

### 激活环境

```bash
source .venv/bin/activate
```

### 查看平台字幕列表

```bash
.venv/bin/yt-dlp --list-subs "视频URL"
```

### 下载已有字幕

```bash
.venv/bin/yt-dlp --skip-download --write-subs --write-auto-subs --sub-lang zh-Hans,zh-CN,en "视频URL"
```

### 本地转录，推荐先用 medium

```bash
.venv/bin/python tools/transcribe.py raw/media/your-video.mp4 --model medium --language zh
```

### 高精度转录，使用 large-v3

```bash
.venv/bin/python tools/transcribe.py raw/media/your-video.mp4 --model large-v3 --language zh
```

## 模型建议

- `medium`：推荐默认值。医学课中文转录质量和速度比较平衡，适合先跑完整流程。
- `large-v3`：精度更高，适合最终稿、术语密集课程、口音/噪声较多视频；缺点是下载体积大、CPU 很慢、内存占用更高。
- CPU 环境默认参数：`--device cpu --compute-type int8`。
- 如果以后有 CUDA GPU，可改为：`--device cuda --compute-type float16`。

- 处理医学课程 ASR 后必须进行术语核查。
- ASR 输出默认进入 `outputs/asr/`，不能直接进入长期 `wiki/`。
