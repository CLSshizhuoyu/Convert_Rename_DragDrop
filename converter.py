import sys
import os
from pathlib import Path

# ---------- 1. 从 exe 文件名获取目标格式 ----------
exe_name = Path(sys.argv[0]).stem.lower()   # 去掉 .exe，得到 "png" / "jpg" / "webp" ...
target_ext = exe_name                      # 目标扩展名（小写）

# 扩展名别名映射（避免 "jpg" 被当成未知格式）
EXT_ALIAS = {
    "jpg": "jpeg",
    "jpeg": "jpeg",
    "tif": "tiff",
    "tiff": "tiff",
}

# 支持的图片格式（Pillow 可读写）
IMAGE_EXTS = {"png", "jpg", "jpeg", "webp", "gif", "bmp", "tiff", "avif"}

# ---------- 2. 获取拖入的文件列表 ----------
if len(sys.argv) < 2:
    print("请将图片文件拖拽到本程序图标上。")
    sys.exit(0)

input_files = [Path(p) for p in sys.argv[1:] if os.path.exists(p)]
if not input_files:
    print("未检测到有效文件。")
    sys.exit(0)

# ---------- 3. 图片转换函数 ----------
def convert_image(src: Path, dst_ext: str) -> Path:
    try:
        from PIL import Image
    except ImportError:
        raise RuntimeError("缺少 Pillow，请执行: pip install pillow")

    dst = src.with_suffix(f".{dst_ext}")
    if dst.exists():
        dst.unlink()  # 覆盖旧文件

    img = Image.open(src)
    # 目标格式不支持透明而源图带透明通道时，先转 RGB
    if dst_ext in {"jpeg", "jpg", "bmp"} and img.mode in ("RGBA", "LA", "P"):
        img = img.convert("RGB")
    img.save(dst, format=EXT_ALIAS.get(dst_ext, dst_ext).upper())
    return dst

# ---------- 4. 主循环 ----------
def main():
    success = 0
    failed = 0
    for src in input_files:
        src_ext = src.suffix.lower().lstrip(".")

        if src_ext not in IMAGE_EXTS:
            print(f"跳过（非支持的图片格式）: {src.name}")
            failed += 1
            continue

        # 若源文件已是目标格式，直接跳过
        if src_ext == target_ext or {src_ext, target_ext} == {"jpg", "jpeg"}:
            print(f"跳过（已是 {target_ext.upper()}）: {src.name}")
            continue

        try:
            dst = convert_image(src, target_ext)
            print(f"{src.name}  ->  {dst.name}")
            success += 1
        except Exception as e:
            print(f"[失败] {src.name} : {e}")
            failed += 1

    print(f"\n完成：成功 {success}，失败 {failed}。输出文件已保存在各源文件所在目录。")

if __name__ == "__main__":
    main()