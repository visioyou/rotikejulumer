import os
import tempfile
from pathlib import Path

LINE = (
    "Thin mayo outside 2 sourdough slices, 60g grated sharp cheddar + 30g "
    "mozzarella piled right to the edges, dry pan on low 3 min a side, lid on "
    "for the first 2, press once, rest 1 min before cutting."
)


def main():
    # bounty wants one line, 1-200 chars; fail loudly instead of shipping junk
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"

    fd, tmp_name = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE + "\n")
            f.flush()
            os.fsync(f.fileno())
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, target)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except FileNotFoundError:
            pass
        raise


if __name__ == "__main__":
    main()
