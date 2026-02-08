import pytest


# Fixture-factory
@pytest.fixture
def cli_case_factory():
    def make(
            command: str,
            nums: list[float] | None = None,
            *,
            group: str | None = None,
            expected_code: int = 0,
            expected_out: str | None = None,
            bad_tail: list[str] | None = None
    ):
        if expected_out is None:
            raise ValueError("Expected is None")

        if bad_tail is not None:
            if group is None:
                if command in ("add", "sub", "mul", "div"):
                    group = "calc"
                elif command in ("mean", "median"):
                    group = "stats"
                else:
                    raise ValueError("group is required for unknown command in bad_tail mode")
            return [group, command] + bad_tail, expected_code, expected_out

        if command in ("add", "sub", "mul", "div"):
            if len(nums) != 2:
                raise ValueError("Сalc commands expect exactly 2 numbers")

            args = ["calc", command, "--a", str(nums[0]), "--b", str(nums[1])]
            return args, expected_code, expected_out

        elif command in ("mean", "median"):
            if not nums:
                raise ValueError("Stats commands expect at least one number")
            args = ["stats", command, "--nums"] + [str(i) for i in nums]
            return args, expected_code, expected_out

        else:
            raise ValueError(f"Unknown command: {command}")

    return make
