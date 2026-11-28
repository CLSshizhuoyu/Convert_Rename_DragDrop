[English](README.md) | **简体中文**

# Convert_Rename_DragDrop

> 把 `converter.exe` 改名为 `png.exe`，把图片拖上去，就在同目录得到 PNG。  
> 改个名字，换种格式。支持常见图片格式，免安装、免命令行。

![platform](https://img.shields.io/badge/platform-Windows-blue)
![python](https://img.shields.io/badge/Python-3.9%2B-yellow)
![license](https://img.shields.io/badge/license-MIT-green)

---
## 演示
### 使用流程
<img src="demo.gif" width="60%" alt="Conversion Process">

### 转换结果
<img src="demo.png" width="30%" alt="Conversion Result">

---
## 这是什么？

**Convert_Rename_DragDrop** 是一个 Windows 拖拽式图片格式转换器。

它没有复杂的界面，也不需要输入命令。你只需要：

1. 下载 `converter.exe`
2. 把它复制并重命名为目标格式，例如 `png.exe`、`webp.exe`、`jpg.exe`
3. 把图片文件拖到对应 exe 图标上
4. 转换后的文件会保存在**源文件所在目录**

程序会从自身 exe 的文件名读取目标格式。  
例如：

- `png.exe` → 输出 PNG
- `webp.exe` → 输出 WebP
- `jpg.exe` → 输出 JPEG
- `bmp.exe` → 输出 BMP

> 注意：不要直接使用 `converter.exe` 拖文件。请先把它重命名为目标格式名，例如 `png.exe`。

---

## 特性

- **改名即转格式**：exe 文件名就是输出格式
- **拖拽操作**：把图片拖到 exe 图标上即可
- **输出到源目录**：转换文件保存在原图旁边
- **支持多文件**：一次可拖入多张图片
- **免安装**：单文件 exe，便携使用
- **无需 ffmpeg**：仅处理图片，依赖 Pillow
- **自动跳过**：源文件已经是目标格式时跳过
- **透明通道处理**：转 JPEG/BMP 时自动转为 RGB，避免保存失败
- **同名覆盖**：目标文件已存在时直接覆盖，不生成 `(1)` 副本

---

## 下载与使用

### 1. [下载 exe](https://github.com/CLSshizhuoyu/Convert_Rename_DragDrop/releases/latest/download/converter.exe)

从以下位置下载 `converter.exe`：

- **Releases** 页面（推荐）
- 或仓库根目录中的 `converter.exe`（如果作者直接上传了 exe）

> 建议把 exe 放在 Releases 中发布，仓库根目录保留源码和 README。这样下载更清晰，也避免仓库体积过大。

### 2. 重命名 exe

把 `converter.exe` 复制多份，按目标格式重命名：

| exe 文件名 | 输出格式 | 示例输出 |
|---|---|---|
| `png.exe` | PNG | `photo.png` |
| `jpg.exe` | JPEG | `photo.jpg` |
| `jpeg.exe` | JPEG | `photo.jpeg` |
| `webp.exe` | WebP | `photo.webp` |
| `gif.exe` | GIF | `photo.gif` |
| `bmp.exe` | BMP | `photo.bmp` |
| `tiff.exe` | TIFF | `photo.tiff` |
| `tif.exe` | TIFF | `photo.tif` |
| `avif.exe` | AVIF | `photo.avif` |

### 3. 拖拽转换

把一张或多张图片拖到对应 exe 图标上。

示例：

```text
D:\tools\
├── png.exe
├── webp.exe
