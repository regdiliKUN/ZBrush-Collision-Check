**简体中文** | [English](README.en.md) | [日本語](README.ja.md)

# ZBrush 碰撞检测插件（ZBrush Collision Check）

一键检查 ZBrush 里所有子工具（SubTool）两两之间有没有穿插、相交——手办分件 3D 打印前的干涉自检，再也不用靠肉眼一个个转着看。

- ✅ 支持 **ZBrush 2026.1**、**ZBrush 2025.0.1** 和 **ZBrush 2022.0.5**（三版均已实机测试）
  - 2026.1 起安装目录不再有 `ZStartup`，宏改放 `ZData\Macros`，安装器会自动判断，无需手动改路径
- ✅ **不用装 Python**：下载安装包，双击 `安装.bat` 就能用，换电脑也一样
- ✅ 中、英、日三种语言的结果窗口（日文版 v1.2.0 新增）：直接列出“哪个部件和哪个部件撞了”
- ✅ 两种模式：**快速检测**（只判断撞没撞，速度快）/ **完整检测**（列出每一对的全部相交点和坐标）
- ✅ 只读检测：只导出、不修改你的模型；检测完自动恢复你原来的选中和显示状态

![ZBrush 碰撞检测实录：Quick Check 列出子工具 1 和子工具 2 相交 / Quick Check identifies the two intersecting cubes.](docs/media/CollisionCheck.gif)

[16 秒实录 · Watch MP4](docs/media/CollisionCheck.mp4) · [中文字幕](docs/media/CollisionCheck.zh-CN.srt) · [English subtitles](docs/media/CollisionCheck.en.srt)

在 ZBrush 2025.0.1 中，将[演示模型](docs/media/CollisionDemo.obj)按零件拆成两个子工具。左上方为子工具 2，右下方为子工具 1。点击 **宏 → Collision Check → Quick Check**，结果窗口列出「子工具 1 × 子工具 2」。演示方块改自[仓库的相交测试件](tests/fixtures/01_相交.obj)，错开位置以便看清穿插。

> 觉得好用的话，点个 ⭐ Star 支持一下 · If you find it useful, please give it a ⭐ Star!

## 下载安装

1. 打开 [Releases 页面](../../releases/latest)，下载 `ZBrush-Collision-Check-v*.zip` 并解压。
2. **先关闭 ZBrush**，双击解压目录里的 `安装.bat` 安装中文版，双击 `Install-EN.bat` 安装英文版，双击 `Install-JA.bat` 安装日文版。
   安装程序会自动找到电脑上的 ZBrush（注册表 + 常见安装目录），并把检测程序装到 `C:\ZBCollision`。
3. 重新打开 ZBrush。

> ZBrush 装在比较特别的位置、没被自动找到？用命令行运行：
> `安装.bat --zbrush-path "你的ZBrush安装目录"`（就是有 ZBrush.exe 的那一层）。

## English quick start

Close ZBrush, extract the Release ZIP, and run `Install-EN.bat`. The ZIP includes a standalone detector. Reopen ZBrush, enter Edit mode with two or more SubTools, then choose **Macro → Collision Check → Quick Check** or **Full Check**. Reports are saved by default to `C:\ZBCollision`.

## 使用方法

1. 打开模型，按 **T** 进入 Edit 编辑模式（至少要有 2 个子工具）。
2. 顶部菜单 **宏（Macro）** → **Collision Check** 文件夹：
   - **Quick Check**：快速检测，每对只记第一处相交点；
   - **Full Check**：完整检测，列出每对的全部相交点。
3. 稍等几秒，会弹出所选语言的结果窗口。结果同时保存在 `C:\ZBCollision\`：
   中文版生成 `完整报告.txt` 和 `碰撞检测记录.txt`，英文版和日文版生成 `report.txt` 和 `collision_log.txt`。两个版本都生成 `result.json`。

子工具在报告里按面板顺序显示为「子工具 1、子工具 2……」（1 = 子工具列表最上面那个）。

## 工作原理

ZBrush 的脚本拿不到网格的三角面数据，所以插件分两步走：

1. **ZScript 宏**：逐个选中子工具 → 只显示它 → 导出为 `sub_N.obj`，导出完恢复原状态；
2. **检测引擎**（Python + NumPy，已打包成 exe）：包围盒粗筛 + 三角面精确相交判定（Möller–Trumbore 边-面求交）+ 射线法判断“一个部件整个藏在另一个里面”的情况。

说明：一个部件**完全包在另一个里面**（表面不接触）也算相交，这是有意为之。

## 从源码构建（开发者）

需要 Python 3 + numpy + pyinstaller：

```
installer\build_exe.bat          重新生成宏、打包检测引擎与安装程序
py -3 tests\回归测试.py           回归测试
py -3 tests\宏逻辑模拟.py         宏流程模拟
py -3 tests\英文模式测试.py       英文界面回归测试
py -3 tests\日文模式测试.py       日文界面回归测试（含翻译覆盖检查）
py -3 installer\自检.py           安装后自检
```

目录：`engine/` 检测引擎 · `zscript/` 宏生成器与生成的宏 · `installer/` 安装程序 · `tests/` 测试 · `docs/使用说明.html` 图文说明。

## English

An English interface is available (macro messages, result window, report and log). Install it with **`Install-EN.bat`** instead of `安装.bat` (or run the installer with `--lang en`). A Japanese interface is installed with `Install-JA.bat` (`--lang ja`). Everything else is the same: close ZBrush, run the installer, reopen ZBrush, then use **Macro > Collision Check > Quick Check / Full Check**. Results are saved to `C:\ZBCollision\report.txt` and `collision_log.txt`.

The English build has passed the automated tests but has not yet been tried inside ZBrush; please report anything odd in Issues.

## 许可

[AGPL-3.0](LICENSE)
