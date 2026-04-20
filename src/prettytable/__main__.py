from __future__ import annotations

import argparse
import sys

from prettytable import PrettyTable, TableStyle
from prettytable.colortable import ColorTable, Theme, Themes

FIELD_NAMES = ["City name", "Area", "Population", "Annual Rainfall"]
ROWS = [
    ["Adelaide", 1295, 1158259, 600.5],
    ["Brisbane", 5905, 1857594, 1146.4],
    ["Darwin", 112, 120900, 1714.7],
    ["Hobart", 1357, 205556, 619.5],
    ["Melbourne", 1566, 3806092, 646.9],
    ["Perth", 5386, 1554769, 869.4],
    ["Sydney", 2058, 4336374, 1214.8],
]

STYLE_NAMES = {style.name.lower(): style for style in TableStyle}

FORMAT_CHOICES = ("text", "html", "json", "csv", "latex", "mediawiki", "rst")


def build_demo_table(
    *,
    title: str | None = None,
    sortby: str | None = None,
    reversesort: bool = False,
    align: str | None = None,
    fields: list[str] | None = None,
) -> PrettyTable:
    """Build a PrettyTable with demo city data.

    Arguments:

    title - optional table title
    sortby - name of field to sort by
    reversesort - sort in descending order
    align - alignment for all columns ("l", "c", or "r")
    fields - list of field names to include
    """
    table = PrettyTable()
    table.field_names = FIELD_NAMES
    for row in ROWS:
        if row[0] == "Hobart":
            table.add_row(row, divider=True)
        else:
            table.add_row(row)

    if title:
        table.title = title
    if sortby:
        table.sortby = sortby
        table.reversesort = reversesort
    if align:
        table.align = align
    if fields:
        table.fields = fields

    return table


def display_table(
    table: PrettyTable,
    *,
    out_format: str = "text",
    style: TableStyle | None = None,
    header: bool = True,
    border: bool = True,
) -> str:
    """Format a table for display.

    Arguments:

    table - the PrettyTable instance
    out_format - output format (text, html, json, csv, latex, mediawiki, rst)
    style - optional TableStyle to apply
    header - whether to show the header
    border - whether to show borders
    """
    if style is not None:
        table.set_style(style)

    return table.get_formatted_string(
        out_format,
        header=header,
        border=border,
    )


def build_parser() -> argparse.ArgumentParser:
    """Build the argument parser for the prettytable CLI."""
    parser = argparse.ArgumentParser(
        prog="prettytable",
        description="Display demo tables using PrettyTable library.",
    )
    parser.add_argument(
        "--style",
        choices=list(STYLE_NAMES.keys()),
        default=None,
        help="Table style to use (default: show all styles)",
    )
    parser.add_argument(
        "--format",
        choices=FORMAT_CHOICES,
        default="text",
        dest="out_format",
        help="Output format (default: text)",
    )
    parser.add_argument(
        "--title",
        default=None,
        help="Optional table title",
    )
    parser.add_argument(
        "--sortby",
        default=None,
        help="Field name to sort by",
    )
    parser.add_argument(
        "--reversesort",
        action="store_true",
        default=False,
        help="Sort in descending order",
    )
    parser.add_argument(
        "--align",
        choices=["l", "c", "r"],
        default=None,
        help="Column alignment (l=left, c=center, r=right)",
    )
    parser.add_argument(
        "--no-header",
        action="store_true",
        default=False,
        help="Hide the header row",
    )
    parser.add_argument(
        "--no-border",
        action="store_true",
        default=False,
        help="Hide table borders",
    )
    parser.add_argument(
        "--fields",
        nargs="+",
        default=None,
        help="Fields to display (space-separated)",
    )
    parser.add_argument(
        "--color",
        action="store_true",
        default=False,
        help="Use ColorTable with all themes instead of PrettyTable",
    )
    return parser


def run_demo_all_styles(table: PrettyTable) -> None:
    """Display the table in every available style."""
    for style in TableStyle:
        print("PrettyTable style:", style.name)
        print()
        table.set_style(style)
        print(table)
        print()


def run_demo_color_themes() -> None:
    """Display a ColorTable in every available theme."""
    table = ColorTable()
    table.field_names = FIELD_NAMES
    for row in ROWS:
        if row[0] == "Hobart":
            table.add_row(row, divider=True)
        else:
            table.add_row(row)

    for name, theme in vars(Themes).items():
        if isinstance(theme, Theme):
            print("ColorTable theme:", name)
            print()
            table.theme = theme
            print(table)
            print()


def main(argv: list[str] | None = None) -> None:
    """Main entry point for the prettytable CLI."""
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.color:
        run_demo_color_themes()
        return

    table = build_demo_table(
        title=args.title,
        sortby=args.sortby,
        reversesort=args.reversesort,
        align=args.align,
        fields=args.fields,
    )

    if args.style is None and args.out_format == "text":
        run_demo_all_styles(table)
        run_demo_color_themes()
        return

    style = STYLE_NAMES[args.style] if args.style else None
    output = display_table(
        table,
        out_format=args.out_format,
        style=style,
        header=not args.no_header,
        border=not args.no_border,
    )
    print(output)


if __name__ == "__main__":
    main()
