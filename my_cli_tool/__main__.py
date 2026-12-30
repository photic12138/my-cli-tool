"""命令行入口：python -m my_cli-tool 或安装后的 my-cli-tool 命令。"""

from __future__ import annotations

import argparse

from . import __version__


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="my-cli-tool",
        description="一个用 Python 编写的命令行工具。",
    )
    parser.add_argument(
        "--version", action="version", version=f"my-cli-tool {__version__}"
    )
    # TODO: 在此添加子命令与参数
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    # TODO: 根据参数实现业务逻辑
    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
