from opsforge.cli import build_parser, main


def test_ask_accepts_output_path():
    args = build_parser().parse_args(
        ["ask", "Windows Update fails", "--out", "reports/update.md"]
    )

    assert args.out.as_posix() == "reports/update.md"


def test_ask_saves_the_printed_report(tmp_path, capsys):
    output = tmp_path / "nested" / "report.md"

    result = main(["ask", "VPN connects but internal DNS fails", "--out", str(output)])

    printed = capsys.readouterr().out
    assert result == 0
    assert output.exists()
    assert output.read_text(encoding="utf-8") == printed
    assert "# OpsForge Troubleshooting Plan" in printed
    assert "vpn.md" in printed
    assert "dns.md" in printed


def test_ask_without_output_does_not_write_a_report(tmp_path, capsys, monkeypatch):
    monkeypatch.chdir(tmp_path)

    assert main(["ask", "Windows Update fails"]) == 0

    assert "# OpsForge Troubleshooting Plan" in capsys.readouterr().out
    assert not (tmp_path / "reports").exists()
