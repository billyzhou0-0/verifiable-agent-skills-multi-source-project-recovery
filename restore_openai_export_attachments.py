#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从 OpenAI 官方导出还原文档类附件（docx/md/txt/zsh）为纯文本并生成索引。

用法:
    python3 restore_openai_export_attachments.py <导出目录> <输出目录> [附件映射.json]

映射默认路径: <输出目录>/附件映射.json（dict: ".dat文件名" -> "原始文件名"）。
输出: <输出目录>/<原名去扩展名>.txt  +  <输出目录>/00C_原始文档索引.md
只读导出目录，只写输出目录。2026-08-06 实战 43/43 成功（docx 39+md 2+txt 1+zsh 1）。
"""
import json, os, re, sys, zipfile, html

def extract_docx(path):
    with zipfile.ZipFile(path) as z:
        xml = z.read("word/document.xml").decode("utf-8", errors="replace")
    xml = re.sub(r"</w:p>|</w:tr>|</w:tc>", "\n", xml)
    xml = re.sub(r"<w:tab[^>]*/>", "\t", xml)
    xml = re.sub(r"<w:br[^>]*/>", "\n", xml)
    text = re.sub(r"<[^>]+>", "", xml)
    text = html.unescape(text)
    lines = [ln.strip() for ln in text.split("\n")]
    out, blank = [], 0
    for ln in lines:
        if ln:
            out.append(ln); blank = 0
        else:
            blank += 1
            if blank <= 1:
                out.append("")
    return "\n".join(out).strip()

def extract_text_file(path):
    raw = open(path, "rb").read()
    for enc in ("utf-8", "gbk", "latin-1"):
        try:
            return raw.decode(enc).strip()
        except UnicodeDecodeError:
            continue
    return raw.decode("utf-8", errors="replace").strip()

def safe_name(name):
    base = re.sub(r'[/\\:*?"<>|]', "_", os.path.splitext(name)[0])
    return base + ".txt"

def main():
    if len(sys.argv) < 3:
        print(__doc__); sys.exit(1)
    src, base = sys.argv[1], sys.argv[2]
    map_path = sys.argv[3] if len(sys.argv) > 3 else os.path.join(base, "附件映射.json")
    doc_exts, img_exts = {".docx", ".md", ".txt", ".zsh"}, {".png", ".jpeg", ".jpg"}
    with open(map_path, encoding="utf-8") as f:
        mapping = json.load(f)
    rows_doc, rows_img, rows_other, fail, used = [], [], [], [], {}
    for dat, orig in sorted(mapping.items(), key=lambda kv: kv[1].lower()):
        ext = os.path.splitext(orig)[1].lower()
        sp = os.path.join(src, dat)
        if ext in doc_exts:
            out_name = safe_name(orig)
            if out_name in used:
                out_name = os.path.splitext(out_name)[0] + "_dup" + str(used[out_name]) + ".txt"
            used[out_name] = used.get(out_name, 0) + 1
            if not os.path.exists(sp):
                rows_doc.append((orig, ext.lstrip("."), "失败(缺文件)", "-", dat))
                fail.append((dat, orig, "缺文件")); continue
            try:
                text = extract_docx(sp) if ext == ".docx" else extract_text_file(sp)
                with open(os.path.join(base, out_name), "w", encoding="utf-8") as fo:
                    fo.write(text)
                rows_doc.append((orig, ext.lstrip("."), "成功", str(len(text)), dat))
            except Exception as e:
                rows_doc.append((orig, ext.lstrip("."), "失败(" + str(e)[:40] + ")", "-", dat))
                fail.append((dat, orig, str(e)))
        elif ext in img_exts:
            rows_img.append((orig, ext.lstrip("."), "仅登记", "-", dat))
        else:
            rows_other.append((orig, ext.lstrip("."), "仅登记", "-", dat))
    lines = ["# 00C 原始文档索引\n",
             f"> 来源：OpenAI 官方导出（`{src}/*.dat`）+ 附件映射。",
             "> 本目录存放还原后的纯文本（`<原名>.txt`）；图片/音频/视频附件仅登记不还原。\n",
             "## 统计",
             f"- 文档类附件：共 {len(rows_doc)} 个，还原成功 {sum(1 for r in rows_doc if r[2]=='成功')} 个，失败 {sum(1 for r in rows_doc if r[2]!='成功')} 个",
             f"- 图片附件：{len(rows_img)} 个（仅登记）",
             f"- 其他附件：{len(rows_other)} 个（仅登记）\n",
             "## 文档附件还原明细\n",
             "| 原名 | 类型 | 还原状态 | 字符数 | 还原文件 |",
             "|---|---|---|---|---|"]
    for orig, typ, st, n, dat in rows_doc:
        lines.append(f"| {orig} | {typ} | {st} | {n} | `{safe_name(orig)}` |")
    lines += ["", "## 图片附件仅登记\n", "| 原名 | 类型 | 说明 |", "|---|---|---|"]
    for orig, typ, st, n, dat in rows_img:
        lines.append(f"| {orig} | {typ} | 二进制原图保留在导出目录 `{dat}`，未还原 |")
    lines += ["", "## 其他附件仅登记\n", "| 原名 | 类型 | 说明 |", "|---|---|---|"]
    for orig, typ, st, n, dat in rows_other:
        lines.append(f"| {orig} | {typ} | 二进制原文件保留在导出目录 `{dat}`，未还原 |")
    lines.append("")
    idx = os.path.join(base, "00C_原始文档索引.md")
    with open(idx, "w", encoding="utf-8") as fo:
        fo.write("\n".join(lines))
    print(f"文档类 {len(rows_doc)} 个：成功 {sum(1 for r in rows_doc if r[2]=='成功')}，失败 {len(fail)}")
    for f_ in fail:
        print("  失败:", f_[1], "->", f_[2])
    print("索引:", idx)

if __name__ == "__main__":
    main()
