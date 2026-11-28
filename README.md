**English** | [简体中文](README.cn.md)

# Convert_Rename_DragDrop

> Rename `converter.exe` to `png.exe`, drag an image onto it, and get a PNG in the same folder.  
> Change the name, change the format. A portable drag-and-drop image converter for Windows.

![platform](https://img.shields.io/badge/platform-Windows-blue)
![python](https://img.shields.io/badge/Python-3.9%2B-yellow)
![license](https://img.shields.io/badge/license-MIT-green)

---
## Demo
### Process
<img src="demo.gif" width="60%" alt="Conversion Process">

### Result
<img src="demo.png" width="30%" alt="Conversion Result">

---

## What is this?

**Convert_Rename_DragDrop** is a drag-and-drop image format converter for Windows.

No GUI. No command line. Just:

1. Download `converter.exe`
2. Copy and rename it to your target format, such as `png.exe`, `webp.exe`, or `jpg.exe`
3. Drag image files onto the renamed EXE
4. The converted file is saved **next to the source file**

The program reads the target format from its own EXE filename:

- `png.exe` → output PNG
- `webp.exe` → output WebP
- `jpg.exe` → output JPEG
- `bmp.exe` → output BMP

> Do not drag files onto `converter.exe` directly. Rename it to a target format first, such as `png.exe`.

---

## Features

- **Rename to convert**: the EXE filename decides the output format
- **Drag and drop**: drop images onto the EXE icon
- **Output beside source**: converted files are saved in the source folder
- **Multiple files**: drop several images at once
- **Portable**: single EXE, no installation
- **No ffmpeg required**: images only, powered by Pillow
- **Auto skip**: skips files that are already in the target format
- **Transparency handling**: converts to RGB when saving to JPEG/BMP
- **Overwrite**: replaces existing output files instead of creating `(1)` copies

---

## Download and Usage

### 1. [Download the EXE](https://github.com/CLSshizhuoyu/Convert_Rename_DragDrop/releases/latest/download/converter.exe)

Download `converter.exe` from:

- **Releases** page (recommended)
- or the repository root, if the author uploaded the EXE there

> It is recommended to publish `converter.exe` in GitHub Releases and keep the repository root for source code and README. This keeps downloads clear and avoids bloating the repository.

### 2. Rename the EXE

Copy `converter.exe` and rename each copy to your target format:

| EXE filename | Output format | Example output |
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

### 3. Drag and Convert

Drag one or more images onto the renamed EXE icon.

Example:

```text
D:\tools\
├── png.exe
├── webp.exe
