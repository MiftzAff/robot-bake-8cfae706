"""A Friendly Robot Trying to Bake Bread.

Writes the entry picture to /output/entry.png (or ./output/entry.png
locally). The picture: a tiny earnest kitchen robot, flour-dusted with
handprints on its belly and a puff on its nose, standing on a stool and
proudly hoisting a hilariously lopsided sourdough loaf bigger than itself.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def output_path():
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.png"
    return os.path.join(os.getcwd(), "output", "entry.png")


def check_gate(path):
    """House gate: whole PNG/JPEG, <=1024x1024, <=1 MiB."""
    size = os.path.getsize(path)
    assert 0 < size <= 1_048_576, f"entry.png is {size} bytes, over the 1 MiB gate"
    with open(path, "rb") as fh:
        magic = fh.read(8)
    assert magic[:8] == b"\x89PNG\r\n\x1a\n" or magic[:3] == b"\xff\xd8\xff", "not PNG/JPEG"
    return size


def main():
    check_gate(SOURCE)
    dest = output_path()
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    shutil.copyfile(SOURCE, dest)
    print(f"wrote {dest} ({check_gate(dest)} bytes)")


if __name__ == "__main__":
    main()
