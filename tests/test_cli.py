from hello_world.cli import main


def test_cli_default(capsys):
    assert main([]) == 0
    assert capsys.readouterr().out.strip() == "Hello, World!"


def test_cli_named(capsys):
    assert main(["--name", "Alice"]) == 0
    assert capsys.readouterr().out.strip() == "Hello, Alice!"
