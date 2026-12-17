# CUSPEA 十年 · 第二版

吴塘、柳怀祖编，北京大学出版社，2002 年 5 月。ISBN 7-301-00945-3/Z·023。

[下载最新 PDF](https://github.com/Linfye/cuspea/releases/latest/download/CUSPEA.pdf) · [查找原页与源码](INDEX.md) · [校对记录](PROOFREADING.md) · [逐页核对](REVIEW.md) · [原书勘误](ERRATA.md)

本仓库保存一份可编辑的中文 LaTeX 重排稿。正文 314 页，另附 64 页物理试题与解答影印页。引用时请核对原书。书名、原文、署名与图示的权利归相应权利人所有。源码和发布文件含学生名录，请注意访问范围。

## 前言

笔者在很多年前了解到这段历史就一直想找来这本书读一下，[中国科学技术大学新创校友基金会](https://www.ustcif.org.cn/default.php)在 10 多年前发过一个[电子版](https://www.ustcif.org.cn/global/files/File/News/UstcifNews/2014/Cuspea10Y2.PDF)但排版太差笔者就一直想效仿[力学概论](https://github.com/chianjin/outline-of-mechanics)重新用 Tex 排版一下但一直没有时间。直到最近 OpenAi 发布了 GPT-6.3 Astra 笔者就试着让它仿照本书第二版的扫描版重排了一下。一共大概花了一小时左右就完成了所有的排版，LGTM 于是就直接发布了。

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
