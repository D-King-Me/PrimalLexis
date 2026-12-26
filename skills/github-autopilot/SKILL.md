---
name: github-autopilot
display_name: "GitHub 自调用"
description: 不点插件卡片，由助理自己拿 GitHub 连接器读写仓库。当用户说"推到仓里""备份到 GitHub""把主页换了""看看仓库里有什么""开个分支/PR""查这条提交"，或明确要求"别让我每次点插件"时使用。也用于把本地目录整包推成一次提交、把二进制素材以 base64 文本形式入仓、推完拉回校验哈希。
---

# GitHub 自调用

凭据在连接器里，不在磁盘上。本机 `GITHUB_TOKEN` 为空、`gh auth` 未登录，所以**不要走 gh CLI**，一律走连接器工具，会话内即可调用，无需用户点任何卡片。

## 一、拿工具

```text
tool_search("push_files")            → 拿到 mcp__github_oauth__push_files 的 schema
tool_search("get_file_contents")     → 读文件/列目录
tool_search("create_or_update_file") → 单文件写入，改已有文件必须带 sha
tool_search("search_repositories")   → 按名字找仓
tool_search("get_me")                → 确认当前身份
```

拿到 schema 后用 `execute_defer_tool` 按真实参数调用。工具名带 `mcp__github_oauth__` 前缀，别改名。

## 二、整包推一次提交

`scripts/pack_push.py` 把目录转成 `push_files` 要的 `files` 数组：

```bash
python3 scripts/pack_push.py <源目录> --out payload.json --prefix <仓内前缀>
```

- 文本文件按原文进 `content`。
- 二进制（png/jpg/jpg/ico/zip/mp4/ttf/pdf）落成 `<path>.b64` 纯文本，并打印清单。
- 页面若要显示图片，用 `assets/x.png.b64` 配一段 JS 解码成 data URI，别指望 push_files 直传二进制。

提交：

```json
{"owner":"D-King-Me","repo":"PrimalLexis","branch":"main",
 "message":"...","files":[{"path":"index.html","content":"..."}]}
```

## 三、几条硬规矩

- 覆盖别人或用户原有的文件前，先 `get_file_contents` 读一遍，能另存就别覆盖。
- 页面文件与图片分开推，一次调用里文件太多容易超时；先推素材，再推 html。
- 二进制只能以 base64 文本入仓，仓里要留一个解码说明，不然下次没人认得出。
- 提交信息写清"加了什么、换了什么"，不写"update"。

## 四、推完必验

按"远端那份"验收，不认本地这份：

1. `get_file_contents` 拉回同一 path。
2. 与本地文件算 sha256 比对。
3. 报三个数：远端字节数、sha256 前 12 位、一致与否。

本地 `git` 可读不可推，别用它制造"已推送"的假象。

## 五、仓库门牌

| 仓库 | 用途 | 权限 |
| --- | --- | --- |
| `D-King-Me/PrimalLexis` | 公开主页，index.html 即站首页 | admin |
| `D-King-Me/hengdao-ai` | 恒道体系私有备份 | admin |
| `D-King-Me/ai-handshake` | 多家模型握手层 | admin |
| `D-King-Me/-AI` | 早期私有留存 | admin |

账号 `D-King-Me`，头像与主页形象位见 identity-mirror-ledger。
