# -*- coding: utf-8 -*-
"""日文界面（ZBC_LANG=ja / lang.txt=ja）的回归测试。

确认：
  - 报告、摘要、记录、结果窗口文字都输出日文（没有漏翻、退回中文的句子）；
  - "导出不完整 → 结果不可信" 的判断在日文下仍然成立；
  - 合并导出（只有一个未命名子工具）的警告在日文下仍会触发；
  - lang.txt=ja 能被读取，结果文件名用英文名（report.txt 等）；
  - i18n_ja 覆盖引擎和安装程序里全部 T(中, 英) 的英文文本（文件名除外），格式占位符一致。
运行：python tests/日文模式测试.py
"""
import ast
import glob
import os
import re
import sys
import shutil
import tempfile

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE, "engine"))
os.environ["ZBC_LANG"] = "ja"

import i18n                     # noqa: E402
import collision_engine as ce   # noqa: E402
from i18n_ja import JA          # noqa: E402

KANA = re.compile(r"[぀-ヿ]")
# 只在中文里出现、日文不用的字（简体字），出现就说明退回了中文
ZH_ONLY = re.compile(r"[检测报没发现处时个无]")
results = []


def check(name, ok, info=""):
    results.append(ok)
    print("[%s] %s %s" % ("PASS" if ok else "FAIL", name, info))


def cube_obj(path, center, size=1.0, name="T"):
    h = size / 2.0
    cx, cy, cz = center
    v = [(cx-h, cy-h, cz-h), (cx+h, cy-h, cz-h), (cx+h, cy+h, cz-h), (cx-h, cy+h, cz-h),
         (cx-h, cy-h, cz+h), (cx+h, cy-h, cz+h), (cx+h, cy+h, cz+h), (cx-h, cy+h, cz+h)]
    f = [(0, 1, 2), (0, 2, 3), (4, 6, 5), (4, 7, 6), (0, 4, 5), (0, 5, 1),
         (1, 5, 6), (1, 6, 2), (2, 6, 7), (2, 7, 3), (3, 7, 4), (3, 4, 0)]
    with open(path, "w", encoding="utf-8") as fh:
        if name:
            fh.write("g %s\n" % name)
        for p in v:
            fh.write("v %.6f %.6f %.6f\n" % p)
        for a, b, c in f:
            fh.write("f %d %d %d\n" % (a + 1, b + 1, c + 1))


def is_ja(text):
    return bool(KANA.search(text)) and not ZH_ONLY.search(text)


def coverage():
    """引擎 + 安装程序里所有 T(中, 英) 的英文都要有日文（文件名、日志行格式除外）。"""
    skip = {"report.txt", "collision_log.txt", "collision_result.txt", "collision_result.json"}
    missing, bad_fmt = [], []
    files = glob.glob(os.path.join(BASE, "engine", "*.py")) + glob.glob(os.path.join(BASE, "engine", "*.pyw")) \
        + [os.path.join(BASE, "installer", "install.py")]
    fmt = re.compile(r"%[-\d.]*[sdf]")
    for f in files:
        tree = ast.parse(open(f, encoding="utf-8").read())
        for n in ast.walk(tree):
            if isinstance(n, ast.Call) and getattr(n.func, "id", None) == "T" and len(n.args) >= 2 \
                    and isinstance(n.args[1], ast.Constant):
                en = n.args[1].value
                if en in skip or en.startswith("[%s] version="):
                    continue
                if en not in JA:
                    missing.append(en)
                elif fmt.findall(en) != fmt.findall(JA[en]):
                    bad_fmt.append(en)
    check("日文表覆盖全部界面文字", not missing, str(missing[:3]))
    check("日文表格式占位符一致", not bad_fmt, str(bad_fmt[:3]))


def main():
    coverage()
    tmp = tempfile.mkdtemp(prefix="zbc_ja_")
    try:
        check("语言为日文", i18n.lang() == "ja")
        check("结果文件名用英文名", i18n.report_name() == "report.txt"
              and i18n.history_name() == "collision_log.txt")
        check("结果窗口字体", i18n.ui_font() == "Yu Gothic UI")

        cube_obj(os.path.join(tmp, "sub_0.obj"), (0, 0, 0), 1.0, "PartA")
        cube_obj(os.path.join(tmp, "sub_1.obj"), (0.5, 0, 0), 1.0, "PartB")
        with open(os.path.join(tmp, "count.txt"), "w", encoding="ascii") as fh:
            fh.write("2")
        r = ce.run_detection(os.path.join(tmp, "sub_0.obj"), zbrush_version="2025")
        s = ce.format_summary(r)
        check("相交-摘要日文", s.startswith("【結果】干渉が 1 件") and is_ja(s), s)
        t = ce.format_text_report(r)
        check("相交-报告日文", is_ja(t) and "クイック（ペアごとに最初の干渉点のみ）" in t)
        ra = ce.run_detection(os.path.join(tmp, "sub_0.obj"), mode="all")
        check("完整模式文案", "完全（すべての干渉点）" in ce.format_text_report(ra))
        hist = os.path.join(tmp, i18n.history_name())
        ce.append_history(r, hist)
        with open(hist, encoding="utf-8") as fh:
            h = fh.read()
        check("记录日文", "干渉 1 件" in h and not ZH_ONLY.search(h), h[-120:])

        cube_obj(os.path.join(tmp, "sub_1.obj"), (5, 0, 0), 1.0, "PartB")
        r = ce.run_detection(os.path.join(tmp, "sub_0.obj"))
        s = ce.format_summary(r)
        check("分离-摘要日文", s.startswith("【結果】干渉はありません") and is_ja(s), s)

        with open(os.path.join(tmp, "count.txt"), "w", encoding="ascii") as fh:
            fh.write("3")
        os.remove(os.path.join(tmp, "sub_1.obj"))
        r = ce.run_detection(os.path.join(tmp, "sub_0.obj"))
        s = ce.format_summary(r)
        check("残缺导出-日文仍标不可信", s.startswith("【重要】"), s)

        merged = os.path.join(tmp, "merged", "all.obj")
        os.makedirs(os.path.dirname(merged))
        cube_obj(merged, (0, 0, 0), 1.0, name=None)
        r = ce.run_detection(merged)
        check("合并导出-子工具名日文", r.subtools and r.subtools[0].startswith("名前なしサブツール"), str(r.subtools))
        s = ce.format_summary(r)
        check("合并导出-日文仍标不可信", s.startswith("【重要】"), s)

        del os.environ["ZBC_LANG"]
        with open(os.path.join(tmp, "lang.txt"), "w", encoding="utf-8") as fh:
            fh.write("ja\n")
        i18n._lang = "zh"
        check("读取 lang.txt=ja", i18n.load(tmp) == "ja")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    print("=" * 60)
    print("总计 %d 项，通过 %d，失败 %d" % (len(results), sum(results), len(results) - sum(results)))
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
