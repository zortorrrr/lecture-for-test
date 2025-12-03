# Name: Kasithat Panya
# Student ID: 6810545450

from math import pi
from pathlib import Path


def file_guardian(spell_name):
    magic_scroll = Path(spell_name)
    if not magic_scroll.exists():
        print(f"Error: {spell_name} not found.\n")
        return False
    return True


def mystic_report(orb_cnt, box_cnt, cube_cnt, total_cnt, total_zone, parchment=""):
    if parchment != "":
        headline = f"Report for {parchment}"
    else:
        headline = "Grand Total"

    if parchment == "":
        shape_title = "Total shapes:"
        prefix = "overall "
    else:
        shape_title = "Shapes:"
        prefix = ""

    print(f"--- {headline} ---")
    print(f"{shape_title}")
    print(f"  circle: {orb_cnt}")
    print(f"  rectangle: {box_cnt}")
    print(f"  square: {cube_cnt}")
    print(f"Total {prefix}shapes: {total_cnt}")
    print(f"Total {prefix}area: {total_zone:.2f}")
    print("-------------------")


def valid_scroll(tokens):
    if not tokens:
        return False

    rune = tokens[0]
    if rune not in ["circle", "rectangle", "square"]:
        return False

    try:
        if rune == "circle" and len(tokens) == 2:
            float(tokens[1])
            return True
        elif rune == "rectangle" and len(tokens) == 3:
            float(tokens[1])
            float(tokens[2])
            return True
        elif rune == "square" and len(tokens) == 2:
            float(tokens[1])
            return True
    except (ValueError, IndexError):
        return False

    return False


def decode_shape(tokens):
    try:
        glyph = tokens[0]
        val_a = float(tokens[1])
        if len(tokens) > 2:
            val_b = float(tokens[2])
        else:
            val_b = None
    except (ValueError, IndexError):
        return None, None, None
    return glyph, val_a, val_b


def update_ledger(shape, field):
    if shape == "circle":
        minor_book["circle_tally"] += 1
        major_book["circle_tally"] += 1
    elif shape == "rectangle":
        minor_book["rectangle_tally"] += 1
        major_book["rectangle_tally"] += 1
    elif shape == "square":
        minor_book["square_tally"] += 1
        major_book["square_tally"] += 1

    minor_book["total_shapes"] += 1
    minor_book["total_field"] += field
    major_book["total_shapes"] += 1
    major_book["total_field"] += field


major_book = {
    "circle_tally": 0,
    "rectangle_tally": 0,
    "square_tally": 0,
    "total_shapes": 0,
    "total_field": 0
}

if file_guardian("index.txt"):
    with open("index.txt", "r", encoding="utf-8") as archive:
        scroll_list = archive.readlines()

    for scroll_name in scroll_list:
        scroll_name = scroll_name.strip()
        if not scroll_name:
            continue

        if not file_guardian(scroll_name):
            continue

        print(f"Processing file: {scroll_name}")

        with open(Path(scroll_name), "r", encoding="utf-8") as scroll:
            lines = scroll.readlines()

        minor_book = {
            "circle_tally": 0,
            "rectangle_tally": 0,
            "square_tally": 0,
            "total_shapes": 0,
            "total_field": 0
        }

        for incantation in lines:
            symbols = incantation.split()
            if not symbols:
                continue

            if valid_scroll(symbols):
                form, a, b = decode_shape(symbols)

                if form is None:
                    print(f"Error on line: {incantation}", end="")
                    continue

                if form == "circle":
                    field = pi * (a ** 2)
                elif form == "rectangle":
                    field = a * b
                elif form == "square":
                    field = a ** 2

                update_ledger(form, field)
            else:
                print(f"Error on line: {incantation}", end="")

        mystic_report(
            minor_book["circle_tally"],
            minor_book["rectangle_tally"],
            minor_book["square_tally"],
            minor_book["total_shapes"],
            minor_book["total_field"],
            scroll_name
        )
        print()

    mystic_report(
        major_book["circle_tally"],
        major_book["rectangle_tally"],
        major_book["square_tally"],
        major_book["total_shapes"],
        major_book["total_field"]
    )
