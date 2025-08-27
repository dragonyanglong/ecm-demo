import argparse

from ecm_demo.version import __version__  # noqa


def main():
    parser = argparse.ArgumentParser(
        prog="ecm-demo",
        description=(
            "This is the software fayre demo for scikit package.\n\n"
            "For more information, visit: "
            "https://github.com/dragonyanglong/ecm-demo/"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )

    parser.add_argument(
        "--version",
        action="store_true",
        help="Show the program's version number and exit",
    )

    args = parser.parse_args()

    if args.version:
        print(f"ecm-demo {__version__}")
    else:
        # Default behavior when no arguments are given
        parser.print_help()


if __name__ == "__main__":
    main()
