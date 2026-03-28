#!/usr/bin/env python3
"""
录音转文字脚本（Whisper）
用法：python3 transcribe.py <音频文件路径> [--model medium]
输出：同目录下生成 .txt 转录文件，并打印路径
"""
import argparse
import os
import sys

import whisper


def transcribe(audio_path: str, model_name: str = "medium") -> str:
    if not os.path.exists(audio_path):
        print(f"[错误] 文件不存在: {audio_path}", file=sys.stderr)
        sys.exit(1)

    print(f"[Whisper] 加载模型: {model_name} ...", file=sys.stderr)
    model = whisper.load_model(model_name)

    print(f"[Whisper] 转录中: {audio_path} ...", file=sys.stderr)
    result = model.transcribe(audio_path, language="zh", fp16=False)

    transcript = result["text"].strip()

    # 保存到同目录 .txt
    base = os.path.splitext(audio_path)[0]
    out_path = base + ".txt"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(transcript)

    print(f"[Whisper] 转录完成 → {out_path}", file=sys.stderr)
    print(out_path)  # stdout 只输出路径，供调用方捕获
    return out_path


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Whisper录音转文字")
    parser.add_argument("audio", help="音频文件路径")
    parser.add_argument("--model", default="medium", help="Whisper模型（默认medium）")
    args = parser.parse_args()
    transcribe(args.audio, args.model)
