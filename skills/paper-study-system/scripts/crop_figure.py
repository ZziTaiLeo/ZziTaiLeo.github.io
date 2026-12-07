#!/usr/bin/env python3
"""Deterministic PDF page renderer and figure cropper using pdftoppm.

Avoids reading huge PDF binaries directly into LLM context.
Examples:
  # Render pages 17-18 for inspection:
  python3 crop_figure.py render paper.pdf --pages 17 18 --out /tmp/pages

  # Crop a specific region (normalized 0..1 coordinates) to a PNG:
  python3 crop_figure.py crop paper.pdf --page 17 --box 0.09 0.09 0.91 0.43 --out fig10.png
"""

import argparse
import pathlib
import subprocess
import sys


def get_page_size(png_path: pathlib.Path) -> tuple[int, int]:
  out = subprocess.check_output(
      ["sips", "-g", "pixelWidth", "-g", "pixelHeight", str(png_path)],
      text=True,
  )
  width = height = 0
  for line in out.splitlines():
    if "pixelWidth:" in line:
      width = int(line.split(":")[1].strip())
    elif "pixelHeight:" in line:
      height = int(line.split(":")[1].strip())
  return width, height


def cmd_render(args: argparse.Namespace) -> None:
  out_dir = pathlib.Path(args.out)
  out_dir.mkdir(parents=True, exist_ok=True)
  first, last = min(args.pages), max(args.pages)
  prefix = out_dir / "page"
  subprocess.run(
      [
          "pdftoppm",
          "-png",
          "-r",
          str(args.dpi),
          "-f",
          str(first),
          "-l",
          str(last),
          args.pdf,
          str(prefix),
      ],
      check=True,
  )
  for png in sorted(out_dir.glob("page*.png")):
    w, h = get_page_size(png)
    print(f"{png} ({w}x{h})")


def cmd_crop(args: argparse.Namespace) -> None:
  out_path = pathlib.Path(args.out)
  out_path.parent.mkdir(parents=True, exist_ok=True)
  tmp_prefix = out_path.parent / f".tmp_measure_{args.page}"
  subprocess.run(
      [
          "pdftoppm",
          "-png",
          "-r",
          str(args.dpi),
          "-f",
          str(args.page),
          "-l",
          str(args.page),
          "-singlefile",
          args.pdf,
          str(tmp_prefix),
      ],
      check=True,
  )
  tmp_png = tmp_prefix.with_suffix(".png")
  w, h = get_page_size(tmp_png)
  tmp_png.unlink(missing_ok=True)

  x0, y0, x1, y1 = args.box
  px = max(0, int(w * x0))
  py = max(0, int(h * y0))
  pw = max(1, int(w * (x1 - x0)))
  ph = max(1, int(h * (y1 - y0)))

  out_prefix = out_path.with_suffix("")
  subprocess.run(
      [
          "pdftoppm",
          "-png",
          "-r",
          str(args.dpi),
          "-f",
          str(args.page),
          "-l",
          str(args.page),
          "-x",
          str(px),
          "-y",
          str(py),
          "-W",
          str(pw),
          "-H",
          str(ph),
          "-singlefile",
          args.pdf,
          str(out_prefix),
      ],
      check=True,
  )
  print(f"Saved cropped figure: {out_path} ({pw}x{ph})")


def main() -> None:
  parser = argparse.ArgumentParser(description="Render and crop PDF figures.")
  sub = parser.add_subparsers(dest="cmd", required=True)

  p_render = sub.add_parser("render")
  p_render.add_argument("pdf")
  p_render.add_argument("--pages", type=int, nargs="+", required=True)
  p_render.add_argument("--dpi", type=int, default=180)
  p_render.add_argument("--out", required=True)
  p_render.set_defaults(func=cmd_render)

  p_crop = sub.add_parser("crop")
  p_crop.add_argument("pdf")
  p_crop.add_argument("--page", type=int, required=True)
  p_crop.add_argument(
      "--box",
      type=float,
      nargs=4,
      metavar=("X0", "Y0", "X1", "Y1"),
      required=True,
      help="Normalized bounding box in [0, 1]",
  )
  p_crop.add_argument("--dpi", type=int, default=180)
  p_crop.add_argument("--out", required=True)
  p_crop.set_defaults(func=cmd_crop)

  args = parser.parse_args()
  args.func(args)


if __name__ == "__main__":
  main()
