"""World's Worst Guard Dog: 把随仓的 entry.png 复制到 /output/entry.png（仅标准库）。

画面由 draw.py（PIL 程序化绘制，1024x1024 无字卡通）生成后随仓发货，
沙盒无 PIL 依赖风险；main.py 只做复制。
"""
import os
import shutil

# 输出文件名固定为 entry.png（比赛要求 1024x1024 PNG，≤1MiB）
ENTRY_NAME = "entry.png"


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, ENTRY_NAME)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        dst = os.path.join(out_dir, ENTRY_NAME)
        shutil.copyfile(src, dst)
    except OSError:
        dst = os.path.join(os.getcwd(), ENTRY_NAME)
        if os.path.abspath(dst) != os.path.abspath(src):
            shutil.copyfile(src, dst)
    print(dst)


if __name__ == "__main__":
    main()
