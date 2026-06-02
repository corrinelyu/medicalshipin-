FROM python:3.11-slim

ENV DEBIAN_FRONTEND=noninteractive \
    PIP_NO_CACHE_DIR=1 \
    PYTHONUNBUFFERED=1

RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        bash \
        ca-certificates \
        curl \
        ffmpeg \
        git \
    && rm -rf /var/lib/apt/lists/*

RUN groupadd --gid 1000 nmedical \
    && useradd --uid 1000 --gid 1000 --create-home --shell /bin/bash nmedical

WORKDIR /workspace

COPY requirements.txt /tmp/n_medical_requirements.txt
RUN python -m pip install --upgrade pip \
    && python -m pip install -r /tmp/n_medical_requirements.txt

USER nmedical

CMD ["bash"]
