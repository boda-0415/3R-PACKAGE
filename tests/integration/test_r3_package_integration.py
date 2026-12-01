import pytest
from click.testing import CliRunner

from r3_package.scripts.r3_package_script import r3_package_cli


@pytest.mark.parametrize(
    "message, expected",
    [
        ("testing", "Hello world!: testing"),
        ("123", "Hello world!: 123"),
    ],
)
def test_hello_world_cli(message, expected):
    runner = CliRunner()
    result = runner.invoke(
        r3_package_cli, ["--message", message]
    )

    assert result.exit_code == 0
    assert expected in result.output


@pytest.mark.parametrize(
    "numbers, expected",
    [
        ("1,2,3,4,5", "Mean: 3.0"),
        ("5", "Mean: 5.0"),
        ("-1,-2,-3", "Mean: -2.0"),
        ("1.5,2.5", "Mean: 2.0"),
        ("1, 2, 3", "Mean: 2.0"),
    ],
)
def test_calculate_mean_cli(numbers, expected):
    runner = CliRunner()
    result = runner.invoke(
        r3_package_cli, ["--mean", numbers]
    )

    assert result.exit_code == 0
    assert expected in result.output


@pytest.mark.parametrize(
    "numbers",
    ["abc", "1,abc,3", "", "1,,3"],
)
def test_invalid_mean_cli(numbers):
    runner = CliRunner()
    result = runner.invoke(
        r3_package_cli, ["--mean", numbers]
    )

    assert result.exit_code == 2
    assert "Please enter valid comma-separated numbers." in result.output


def test_interactive_message_cli():
    runner = CliRunner()
    result = runner.invoke(
        r3_package_cli, [], input="testing\n"
    )

    assert result.exit_code == 0
    assert "Hello world!: testing" in result.output
