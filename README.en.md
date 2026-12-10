[简体中文](README.md) | **English** | [日本語](README.ja.md)

# ZBrush Collision Check

Check every pair of SubTools in ZBrush for intersections in one click — an interference self-check before 3D-printing split figure parts, so you no longer have to spin the model around and inspect each part by eye.

- ✅ Supports **ZBrush 2026.1**, **ZBrush 2025.0.1** and **ZBrush 2022.0.5** (all three tested on real installs)
  - From 2026.1 the install folder no longer has `ZStartup`; macros go to `ZData\Macros`. The installer detects this automatically, no manual path changes needed
- ✅ **No Python needed**: download the package and double-click the installer; the same on any PC
- ✅ Chinese, English and Japanese result windows (Japanese added in v1.2.0) that list exactly "which part hits which part"
- ✅ Two modes: **Quick Check** (only whether they collide, fast) / **Full Check** (every intersection point and coordinate for each pair)
- ✅ Read-only: it only exports and never modifies your model; your original selection and visibility are restored afterwards

![Quick Check identifies the two intersecting cubes.](docs/media/CollisionCheck.gif)

[16-second recording · Watch MP4](docs/media/CollisionCheck.mp4) · [Chinese subtitles](docs/media/CollisionCheck.zh-CN.srt) · [English subtitles](docs/media/CollisionCheck.en.srt)

In ZBrush 2025.0.1, the [demo model](docs/media/CollisionDemo.obj) is split into two SubTools by part: SubTool 2 at the top left and SubTool 1 at the bottom right. Click **Macro → Collision Check → Quick Check** and the result window lists "SubTool 1 × SubTool 2". The demo cubes are adapted from the repository's [intersection test part](tests/fixtures/01_相交.obj), offset so the overlap is easy to see.

> If you find it useful, please give it a ⭐ Star!

## Download and install

1. Open the [Releases page](../../releases/latest), download `ZBrush-Collision-Check-v*.zip` and unzip it.
2. **Close ZBrush first**, then double-click `Install-EN.bat` in the unzipped folder for the English build, `Install-JA.bat` for the Japanese build, or `安装.bat` for the Chinese build.
   The installer finds ZBrush on your PC automatically (registry + common install folders) and installs the detector to `C:\ZBCollision`.
3. Reopen ZBrush.

> ZBrush installed somewhere unusual and not found automatically? Run from the command line:
> `Install-EN.bat --zbrush-path "your ZBrush install folder"` (the folder that contains ZBrush.exe).

## Usage

1. Open the model and press **T** to enter Edit mode (you need at least 2 SubTools).
2. Top menu **Macro** → **Collision Check** folder:
   - **Quick Check**: fast check, records only the first intersection point of each pair;
   - **Full Check**: full check, lists every intersection point of each pair.
3. After a few seconds a result window in the chosen language appears. Results are also saved in `C:\ZBCollision\`:
   the English and Japanese builds write `report.txt` and `collision_log.txt`, the Chinese build writes `完整报告.txt` and `碰撞检测记录.txt`. Both write `result.json`.

SubTools are shown in the report in panel order as "SubTool 1, SubTool 2 …" (1 = the top one in the SubTool list).

## How it works

ZBrush scripts cannot access a mesh's triangle data, so the plugin works in two steps:

1. **ZScript macro**: selects each SubTool in turn → shows it alone → exports it as `sub_N.obj`, then restores the original state;
2. **Detection engine** (Python + NumPy, packaged as an exe): bounding-box pre-filter + exact triangle intersection (Möller–Trumbore edge-face intersection) + a ray test for the case where "one part is completely hidden inside another".

Note: a part that is **completely enclosed by another** (surfaces not touching) also counts as an intersection. This is intentional.

## Building from source (developers)

Requires Python 3 + numpy + pyinstaller:

```
installer\build_exe.bat          regenerate macros, package the engine and the installer
py -3 tests\回归测试.py           regression tests
py -3 tests\宏逻辑模拟.py         macro flow simulation
py -3 tests\英文模式测试.py       English UI regression tests
py -3 tests\日文模式测试.py       Japanese UI regression tests (incl. translation coverage)
py -3 installer\自检.py           post-install self-check
```

Folders: `engine/` detection engine · `zscript/` macro generator and generated macros · `installer/` installer · `tests/` tests · `docs/使用说明.html` illustrated guide (Chinese).

The English build has passed the automated tests but has not yet been tried inside ZBrush; please report anything odd in Issues.

## License

[AGPL-3.0](LICENSE)
