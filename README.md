# CUSPEA 十年 · 第二版

吴塘、柳怀祖编，北京大学出版社，2002 年 5 月。ISBN 7-301-00945-3/Z·023。

[下载最新 PDF](https://github.com/Linfye/cuspea/releases/latest/download/CUSPEA.pdf) · [查找原页与源码](INDEX.md) · [校对记录](PROOFREADING.md) · [逐页核对](REVIEW.md) · [原书勘误](ERRATA.md)

本仓库保存一份可编辑的中文 LaTeX 重排稿。正文 314 页，另附 64 页物理试题与解答影印页。引用时请核对原书。书名、原文、署名与图示的权利归相应权利人所有。源码和发布文件含学生名录，请注意访问范围。

## 阅读

PDF 第 21–24 页是可点击的目录。点击正文页眉右侧的书名可返回目录。物理部分的页脚可在重排页和扫描页之间往返。仅读正文或打印时选择 PDF 第 1–314 页。

| 内容 | PDF 序号 | 印刷页码 |
|---|---:|---:|
| 序、前言与项目简介 | 3–20 | 1–18 |
| 文录 | 25–69 | 1–46 |
| 学校、报考与考场 | 70–78 | 47–56 |
| 试题分篇页 | 79 | 57 |
| 1980 年物理试题、解答 | 80–120 | 59–99 |
| 1988 年物理试题、解答 | 121–143 | 100–122 |
| 1988 年英语试题、解答 | 144–166 | 123–145 |
| 纪要与通报 | 167–203 | 147–184 |
| 学生名单 | 204–270 | 185–252 |
| 回顾与总结、后记 | 271–314 | 253–297 |
| 物理原页对照 | 315–378 | 59–122 |

## 编译

Windows 下请将 Tectonic 加入 PATH，然后在本目录使用 PowerShell。脚本优先使用本机留存的 `.tools/tectonic.exe`，也支持 PATH 中的 Tectonic。首次在其他机器编译需要下载 TeX 宏包。已有完整缓存时可加 `-Offline`。

```powershell
.\build.ps1
```

其他平台可在仓库根目录执行下列命令。输出目录已随仓库提供。

```sh
tectonic --keep-logs --outdir output/pdf main.tex
```

也可使用带有 ctex、Fandol、TikZ、adjustbox 和 hyperref 的 TeX Live，以 XeLaTeX 编译两遍。本地验证使用 Tectonic 0.17.0。生成的 PDF 位于 `output/pdf/main.pdf`，不纳入 Git。

```sh
xelatex -halt-on-error -output-directory=output/pdf main.tex
xelatex -halt-on-error -output-directory=output/pdf main.tex
```

## 修改与检查

- [main.tex](main.tex) 定义纸张、字体、页眉、图和公式命令。[book.tex](book.tex) 控制篇次、书签、页脚与跳转。
- `pages/` 按重排 PDF 序号命名。为保留原书断行、表格和脚注位置，普通正文采用固定行框。`\Row` 的参数依次是横坐标、基线纵坐标、字号、行宽、文字。坐标每单位为 0.8 bp，字号和行宽以 bp 计。大幅改动文字时需手动调行。
- `physics/` 按第二版扫描 PDF 序号命名。每页独立排版，行内数学用美元符号，独立公式用 `\Eq`。例如 [69.tex](physics/69.tex) 对应重排 PDF 第 80 页。
- `figures/` 中 42 个 TikZ 源文件绘制 49 幅编号图。同一组图共用一个文件。文件名中的数字标明扫描页和从零起算的组号，如 [f70-1.tex](figures/f70-1.tex) 是扫描本第 70 页的第二组图。
- `assets/` 保存物理对照页、原署名及部分生僻字形。重新编译不需要三份原 PDF 或 OCR 模型。

安装 PyMuPDF 后可检查页数、书签、目录、物理双向链接、矢量图、名单行数和编译日志。

```sh
python -m pip install "pymupdf>=1.24"
python tools/check.py
```

## 发布

[GitHub Actions](.github/workflows/release.yml) 在推送 v 开头的标签时用 XeLaTeX 编译两遍，随后检查 PDF 的页序、图形、书签、链接、名单行数和倾斜角度。全部通过后创建同名 Release，附 CUSPEA.pdf、ERRATA.md 和 SHA256SUMS.txt。GitHub 同时提供标签对应的源码包。手动选择 main 运行只构建和检查，不发布。

本地复测倾斜角度可安装 NumPy 后运行 `python tools/geometry.py`。发布新版本时，请将下例替换为未使用的版本号。

```sh
git tag -a v1.0.1 -m "《CUSPEA 十年》第二版 v1.0.1"
git push origin main v1.0.1
```
