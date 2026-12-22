from pathlib import Path
import shutil

desktop = Path.home() / "Desktop"
if not (desktop / "测试整理文件夹").exists():
    onedrive_desktop = Path.home() / "OneDrive" / "Desktop"
    if (onedrive_desktop / "测试整理文件夹").exists():
        desktop = onedrive_desktop

target_dir = desktop / "测试整理文件夹"
print(f"正在整理：{target_dir}")
if not target_dir.exists():
    print("找不到【测试整理文件夹】，请确认它在桌面上。")
    exit()

categories = {
    "图片": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".tiff", ".svg", ".heic"},
    "文档": {".doc", ".docx", ".pdf", ".txt", ".rtf", ".odt", ".xls", ".xlsx", ".csv", ".ppt", ".pptx", ".md"},
    "视频": {".mp4", ".mov", ".avi", ".mkv", ".wmv", ".flv", ".webm", ".m4v", ".mpeg", ".mpg"},
    "压缩包": {".zip", ".rar", ".7z", ".tar", ".gz", ".bz2", ".xz"},
}

ignore_ext = {".lnk", ".py", ".url"}
ignore_names = {"移动日志.txt"}

def get_category(suffix):
    suffix = suffix.lower()
    for cat, exts in categories.items():
        if suffix in exts:
            return cat
    return "其他"

def safe_dest(folder, filename):
    dest = folder / filename
    if not dest.exists():
        return dest
    stem = Path(filename).stem
    suffix = Path(filename).suffix
    i = 1
    while True:
        candidate = folder / f"{stem} ({i}){suffix}"
        if not candidate.exists():
            return candidate
        i += 1

files = [
    p for p in target_dir.iterdir()
    if p.is_file()
    and p.suffix.lower() not in ignore_ext
    and p.name not in ignore_names
    and not p.name.startswith("~$")
]

print(f"找到 {len(files)} 个可整理文件：")
for f in files:
    print(f"准备把 [{f.name}] 移到 [{get_category(f.suffix)}]")

print("\n开始真正移动...")
logs = []
for f in files:
    cat = get_category(f.suffix)
    cat_dir = target_dir / cat
    cat_dir.mkdir(exist_ok=True)
    dest = safe_dest(cat_dir, f.name)
    try:
        shutil.move(str(f), str(dest))
        msg = f"成功: {f.name} -> {cat}/{dest.name}"
        print(msg)
        logs.append(msg)
    except Exception as e:
        msg = f"失败: {f.name} ({e})"
        print(msg)
        logs.append(msg)

log_file = target_dir / "移动日志.txt"
log_file.write_text("\n".join(logs), encoding="utf-8")
print(f"\n整理完成！日志：{log_file}")