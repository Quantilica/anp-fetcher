"""Standalone command-line interface for anp-fetcher."""

from quantilica.core.standalone import load_host_app, standalone_main

app, _PLUGIN_ERROR = load_host_app(f"{__package__}.plugin")


def main(argv: list[str] | None = None) -> None:
    """Entry point for the standalone CLI.

    Args:
        argv (list[str] | None): Optional list of command-line arguments.
    """
    standalone_main(app, _PLUGIN_ERROR, install_name="anp", argv=argv)


if __name__ == "__main__":
    main()
