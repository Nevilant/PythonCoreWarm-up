import pytest

from core.cli import main


def _stdout(capsys):
    return capsys.readouterr().out.strip()


def _run_cli_case(capsys, args):
    code = main(args)
    out = _stdout(capsys)
    return code, out


@pytest.mark.parametrize(
    "command, nums, expected_out",
    [
        ("add", [2.5, 2.5], "5.0"),
        ("div", [81, 9], "9.0"),
        ("mean", [1, 2, 3], "2.0"),
    ],
    ids=[
        "add_2.5_2.5",
        "div_81_9",
        "mean_1_2_3"
    ]
)
def test_cli_success_factory_parametrize(capsys, cli_case_factory, command, nums, expected_out):
    args, expected_code, expected_out = cli_case_factory(command, nums, expected_out=expected_out)
    code, out = _run_cli_case(capsys, args)
    assert code == expected_code
    assert out == expected_out


@pytest.mark.parametrize(
    "command, tail, expected_code, expected_out",
    [
        ("sub",    ["--a", "1"],                  2, "Not enough arguments"),
        ("mul",    ["--a", "1", "--b", "2", "3"], 2, "Too many arguments"),
        ("add",    ["--x", "1", "--b", "2"],      2, "Bad format"),
        ("div",    ["--a", "2", "--b", "0"],      1, "division by zero"),
        ("mean",   ["1", "2", "3"],               2, "Bad format"),
        ("median", ["--nums"],                    2, "Not enough arguments"),
    ],
    ids=[
        "sub_not_enough_args",
        "mul_too_many_args",
        "add_bad_format",
        "div_domain_error",
        "mean_bad_format",
        "median_not_enough_args",
    ]
)
def test_cli_errors_known_commands(
    capsys, cli_case_factory,
    command, tail, expected_code, expected_out
):
    args, code_expected, out_expected = cli_case_factory(
        command,
        bad_tail=tail,
        expected_code=expected_code,
        expected_out=expected_out,
    )

    code, out = _run_cli_case(capsys, args)

    assert code == code_expected
    assert out_expected in out


@pytest.mark.parametrize(
    "group, command, tail, expected_code, expected_out",
    [
        ("calc", "wut", ["--a", "2", "--b", "2"], 2, "Unknown command: wut"),
    ],
    ids=[
        "unknown_calc_command",
    ]
)
def test_cli_errors_unknown_commands(capsys, cli_case_factory, group, command, tail, expected_code, expected_out):
    args, code_expected, out_expected = cli_case_factory(
        command,
        group=group,
        bad_tail=tail,
        expected_code=expected_code,
        expected_out=expected_out,
    )

    code, out = _run_cli_case(capsys, args)

    assert code == code_expected
    assert out_expected in out


@pytest.mark.parametrize(
    "unknown_group, command, tail, expected_code, expected_out",
    [
        ("wut", "add", ["--a","1","--b","2"], 2, "Unknown group: wut")
    ],
    ids=[
        "unknown_group",
    ]
)
def test_cli_errors_unknown_groups(capsys, cli_case_factory, unknown_group, command, tail, expected_code, expected_out):
    args, code_expected, out_expected = cli_case_factory(
        command,
        group=unknown_group,
        bad_tail=tail,
        expected_code=expected_code,
        expected_out=expected_out,
    )
    code, out = _run_cli_case(capsys, args)

    assert code == code_expected
    assert out_expected in out
