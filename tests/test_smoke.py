"""骨架冒烟测试：验证 CLI 入口可正常解析参数。"""

from my_cli_tool.__main__ import build_parser, main


def test_parser_builds():
    parser = build_parser()
    assert parser.prog == "my-cli-tool"


def test_main_returns_zero(capsys):
    assert main([]) == 0
    out = capsys.readouterr().out
    assert "my-cli-tool" in out
