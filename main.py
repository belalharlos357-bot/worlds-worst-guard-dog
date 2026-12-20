# 入口：把同目录的参赛图复制到输出目录
import os
import shutil
from pathlib import Path

# 参赛图文件名，源与目标共用同一常量
ENTRY_NAME = "entry.png"


def main():
    # 源图固定取脚本所在目录，避免受启动路径影响
    source = Path(__file__).resolve().parent / ENTRY_NAME
    # 输出目录优先读环境变量，未设则用默认 /output
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    target = out_dir / ENTRY_NAME
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        # 源与目标是同一文件时跳过复制
        if source.resolve() != target.resolve():
            shutil.copyfile(source, target)
    except OSError:
        # 主输出目录不可写时，回退到当前工作目录
        target = Path.cwd() / ENTRY_NAME
        if source.resolve() != target.resolve():
            shutil.copyfile(source, target)
    print(target)


if __name__ == "__main__":
    main()
