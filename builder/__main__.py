"""python3 -m builder <out>: build the home page into the folder <out>."""

import argparse
import sys
from pathlib import Path

from builder.catalogue import ADDRESS
from builder.errors import BuildError
from builder.site import build_site


def main(arguments: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="python3 -m builder", description="Bygger hemsidan på gestaltadet.se.")
    parser.add_argument("out", type=Path, help="mappen sidorna skrivs till")
    parser.add_argument("--catalogue", default=ADDRESS, help="var listan över begrepp läses: katalogens adress, eller mappen den är utskriven till (annars %(default)s)")
    parser.add_argument("--source", type=Path, default=Path(__file__).parent.parent, help="mappen med hemsidans texter (annars det här repot)")
    options = parser.parse_args(arguments)
    try:
        build_site(options.source, options.out, options.catalogue)
    except BuildError as error:
        print(f"Bygget stoppades.\n{error}", file=sys.stderr)
        return 1
    print(f"Hemsidan är byggd i {options.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
