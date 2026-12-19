#!/usr/bin/env python3
"""把带情绪标签的文本合成为 MP3（Fish Audio s3-pro-free，免费至 2026-12-31）。

用法：
    export FISH_API_KEY=你的key
    python3 scripts/synthesize.py examples/sample.txt -o out.mp3
    python3 scripts/synthesize.py chapter1.txt -o chapter1.mp3 --voice <reference_id>

纯标准库，无需 pip install。长文本自动按句切段、逐段合成、二进制拼接
（MP3 帧拼接，主流播放器可正常播放；要无缝母带请用 ffmpeg concat 重封装）。
"""
import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request

API_URL = "https://api.fish.audio/v1/tts"
MODEL = "s3-pro-free"  # 写死：漏写或写错 model 头会静默走付费 s3-pro
MAX_CHARS = 800       # 单段上限，超了按句读切分


def split_text(text, limit=MAX_CHARS):
    """按句读切段，尽量不拆句；单句超限时硬切。"""
    parts = re.split(r"(?<=[。！？!?…])", text.replace("\r\n", "\n"))
    chunks, cur = [], ""
    for p in parts:
        if not p:
            continue
        while len(p) > limit:
            if cur:
                chunks.append(cur)
                cur = ""
            chunks.append(p[:limit])
            p = p[limit:]
        if len(cur) + len(p) > limit and cur:
            chunks.append(cur)
            cur = p
        else:
            cur += p
    if cur.strip():
        chunks.append(cur)
    return [c for c in chunks if c.strip()]


def synth_one(text, key, voice=None):
    body = {"text": text, "format": "mp3", "language": "zh-CN"}
    if voice:
        body["reference_id"] = voice
    req = urllib.request.Request(
        API_URL,
        data=json.dumps(body).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
            "model": MODEL,
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=180) as resp:
            try:
                return resp.read()
            except Exception as e:  # 流式响应提前关闭时，取已收到的部分
                partial = getattr(e, "partial", b"")
                if partial:
                    return partial
                raise
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "ignore")[:300]
        hints = {
            401: "API key 无效或没填对，去 fish.audio/app/api-keys 重新复制。",
            402: "余额不足——大概率 model 头没生效走了付费模型，检查脚本是否被改过。",
            403: "账号无权限或被限，确认 key 属于已开通 API 的账号。",
            429: "触发限流（免费档有公平使用上限），等一会儿再跑，或减小单次文本。",
        }
        sys.exit(f"合成失败 HTTP {e.code}：{hints.get(e.code, detail)}")
    except urllib.error.URLError as e:
        sys.exit(f"网络连不上 Fish Audio（{e.reason}），检查网络/代理后重试。")


def main():
    ap = argparse.ArgumentParser(description="Fish Audio s3-pro-free 文本转 MP3")
    ap.add_argument("input", help="输入文本文件（UTF-8，可带 [情绪标签]）")
    ap.add_argument("-o", "--output", default="out.mp3", help="输出 MP3 路径")
    ap.add_argument("--voice", default=os.environ.get("FISH_VOICE_ID"),
                    help="音色 reference_id（可选，也可用环境变量 FISH_VOICE_ID）")
    args = ap.parse_args()

    key = os.environ.get("FISH_API_KEY", "").strip()
    if not key:
        sys.exit("没找到 FISH_API_KEY。先去 fish.audio 免费注册，在 "
                 "fish.audio/app/api-keys 建一个 key，然后：export FISH_API_KEY=你的key")

    with open(args.input, encoding="utf-8") as f:
        text = f.read().strip()
    if not text:
        sys.exit("输入文件是空的。")

    chunks = split_text(text)
    print(f"共 {len(text)} 字，切 {len(chunks)} 段，模型 {MODEL}（免费）")
    audio = b""
    for i, chunk in enumerate(chunks, 1):
        print(f"  合成第 {i}/{len(chunks)} 段（{len(chunk)} 字）…")
        audio += synth_one(chunk, key, args.voice)
    with open(args.output, "wb") as f:
        f.write(audio)
    print(f"完成：{args.output}（{len(audio)/1024:.0f} KB）")


if __name__ == "__main__":
    main()
