#!/usr/bin/env python3
"""把目录打成 push_files 需要的 files 数组。只用标准库。

二进制文件落成 <path>.b64 纯文本，避免连接器拒收。
用法：python3 pack_push.py <src_dir> [--out payload.json] [--prefix repo/path]
"""
import base64
import json
import os
import sys

TEXT_EXT = {".html", ".htm", ".css", ".js", ".json", ".md", ".txt", ".py", ".sh",
            ".yml", ".yaml", ".svg", ".csv", ".ini", ".toml", ".gitignore", ".b64"}
BIN_EXT = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".zip", ".mp4",
           ".mp3", ".ttf", ".otf", ".woff", ".woff2", ".pdf"}


def pack(src, prefix=""):
    files, bins = [], []
    for root, _dirs, names in os.walk(src):
        for n in sorted(names):
            if n.startswith("_") or n.startswith("."):
                continue
            full = os.path.join(root, n)
            rel = os.path.relpath(full, src).replace(os.sep, "/")
            path = (prefix.rstrip("/") + "/" + rel).lstrip("/") if prefix else rel
            ext = os.path.splitext(n)[1].lower()
            if ext in TEXT_EXT:
                with open(full, "r", encoding="utf-8") as f:
                    files.append({"path": path, "content": f.read()})
            else:
                with open(full, "rb") as f:
                    b = f.read()
                files.append({"path": path + ".b64",
                              "content": base64.b64encode(b).decode("ascii")})
                bins.append((path + ".b64", len(b)))
    return files, bins


def main():
    if len(sys.argv) < 2:
        sys.exit("usage: pack_push.py <src_dir> [--out payload.json] [--prefix p]")
    src = sys.argv[1]
    out = "payload.json"
    prefix = ""
    for i, a in enumerate(sys.argv):
        if a == "--out" and i + 1 < len(sys.argv):
            out = sys.argv[i + 1]
        if a == "--prefix" and i + 1 < len(sys.argv):
            prefix = sys.argv[i + 1]
    files, bins = pack(src, prefix)
    with open(out, "w", encoding="utf-8") as f:
        json.dump({"files": files}, f, ensure_ascii=False, indent=1)
    print("payload %s" % out)
    print("files %d" % len(files))
    for p, n in bins:
        print("bin->b64 %s raw=%d" % (p, n))
    print("bytes %d" % os.path.getsize(out))


if __name__ == "__main__":
    main()
