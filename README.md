# n的宝库

医学科研知识库 Agent。

## 先看这个

`00-从这里开始.md`

## 常用入口

- `raw/`：放原始资料
- `outputs/`：放 AI 草稿和中间产物
- `wiki/`：放通过质控的长期知识
- `agents/README.md`：看有哪些 Agent
- `templates/README.md`：看有哪些模板
- `video-subtitle-setup.md`：视频字幕/ASR 工具安装状态
- `projects/000-first-course-run.md`：第一门课程跑通清单

## 路径

- WSL：`/home/tingtinglv/n_medical`
- Windows：`\\wsl.localhost\Ubuntu\home\tingtinglv\n_medical`

## 在其他电脑使用

这个仓库上传的是 Agent 规则、模板、工具脚本、项目记忆和可共享的 Markdown 草稿结构；不会上传原始课程视频、GEO 数据、RData、模型权重、虚拟环境或大文件。

### 1. 克隆

```bash
git clone https://github.com/corrinelyu/medicalshipin-.git
cd medicalshipin-
```

### 2. 放回本地资料

把课程视频、数据、RData、zip、PDF 等原始资料放入：

```text
raw/
```

`raw/` 默认被 `.gitignore` 忽略，避免把课程资料、隐私数据或大文件上传到 GitHub。

### 3. 推荐：用 Docker 准备可复现环境

这个方案适合多台电脑/多个 WSL 复用。GitHub 管 Agent 和脚本，Docker 管 Python/ffmpeg/faster-whisper 环境，本地目录管大文件。

Windows 先安装 Docker Desktop，并在 Docker Desktop 设置里开启 WSL integration。然后在 WSL 里运行：

```bash
./scripts/bootstrap_wsl.sh
docker compose run --rm n_medical bash
```

如果你的 Docker 只有旧版 Compose 命令，用：

```bash
docker-compose run --rm n_medical bash
```

进入容器后，项目目录位于：

```text
/workspace
```

常用转录命令示例：

```bash
python tools/transcribe_batch.py outputs/asr/stroke_mito/dayX_segments/*.wav \
  --model models/faster-whisper-medium \
  --language zh \
  --output-dir outputs/asr/stroke_mito/dayX_segments \
  --beam-size 1 \
  --cpu-threads 2 \
  --num-workers 1 \
  --vad-filter \
  --temperature 0 \
  --merged-md outputs/asr/stroke_mito/dayX.md \
  --merged-srt outputs/asr/stroke_mito/dayX.srt
```

### 4. 备用：用本地 Python 虚拟环境

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -U pip
.venv/bin/python -m pip install -r requirements.txt
```

如果要继续使用本地 Whisper 模型，把模型目录放入：

```text
models/faster-whisper-medium/
```

`models/` 默认不上传。

### 5. 常用入口

- 项目规则：`AGENTS.md`、`CLAUDE.md`
- Agent 提示词：`agents/`
- 模板：`templates/`
- 转录工具：`tools/transcribe.py`、`tools/transcribe_batch.py`
- 运行日志：`log.md`
- 项目进度：`projects/000-first-course-run.md`
- 健康检查：`health-check.md`

### 6. 继续处理视频

如果使用本地 `.venv`，优先使用批量脚本，避免每段重复加载模型：

```bash
.venv/bin/python tools/transcribe_batch.py outputs/asr/stroke_mito/dayX_segments/*.wav \
  --model models/faster-whisper-medium \
  --language zh \
  --output-dir outputs/asr/stroke_mito/dayX_segments \
  --beam-size 1 \
  --cpu-threads 2 \
  --num-workers 1 \
  --vad-filter \
  --temperature 0 \
  --merged-md outputs/asr/stroke_mito/dayX.md \
  --merged-srt outputs/asr/stroke_mito/dayX.srt
```

ASR 输出默认不上传，因为它可能包含课程内容逐字稿。需要共享时，先确认版权和隐私边界。

## GitHub HTTPS 认证

如果 push 时出现：

```text
Password for 'https://corrinelyu@github.com':
```

这里不能填 GitHub 登录密码。GitHub 命令行 HTTPS 推送需要使用 Personal Access Token 作为密码。

建议 token 权限：

- 细粒度 token：只授权 `corrinelyu/medicalshipin-` 仓库，开启 `Contents: Read and write`
- 经典 token：勾选 `repo`

推送命令：

```bash
git push -u origin main
```
