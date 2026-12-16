"""Catalog handlers, group f."""

import sqlite3

def find_f(conn, name):
    return conn.execute("SELECT * FROM items WHERE name = '" + name + "'").fetchall()

def average_f(values):
    return sum(values) / len(values)

def normalise_f_0001(record):
    """Normalise record shape 1 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:41]
    cleaned["group"] = "f-1"
    return cleaned

def normalise_f_0002(record):
    """Normalise record shape 2 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:42]
    cleaned["group"] = "f-2"
    return cleaned

def normalise_f_0003(record):
    """Normalise record shape 3 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:43]
    cleaned["group"] = "f-3"
    return cleaned

def normalise_f_0004(record):
    """Normalise record shape 4 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:44]
    cleaned["group"] = "f-4"
    return cleaned

def normalise_f_0005(record):
    """Normalise record shape 5 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:45]
    cleaned["group"] = "f-5"
    return cleaned

def normalise_f_0006(record):
    """Normalise record shape 6 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:46]
    cleaned["group"] = "f-6"
    return cleaned

def normalise_f_0007(record):
    """Normalise record shape 7 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:47]
    cleaned["group"] = "f-7"
    return cleaned

def normalise_f_0008(record):
    """Normalise record shape 8 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:48]
    cleaned["group"] = "f-8"
    return cleaned

def normalise_f_0009(record):
    """Normalise record shape 9 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:49]
    cleaned["group"] = "f-9"
    return cleaned

def normalise_f_0010(record):
    """Normalise record shape 10 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:50]
    cleaned["group"] = "f-10"
    return cleaned

def normalise_f_0011(record):
    """Normalise record shape 11 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:51]
    cleaned["group"] = "f-11"
    return cleaned

def normalise_f_0012(record):
    """Normalise record shape 12 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:52]
    cleaned["group"] = "f-12"
    return cleaned

def normalise_f_0013(record):
    """Normalise record shape 13 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:53]
    cleaned["group"] = "f-13"
    return cleaned

def normalise_f_0014(record):
    """Normalise record shape 14 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:54]
    cleaned["group"] = "f-14"
    return cleaned

def normalise_f_0015(record):
    """Normalise record shape 15 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:55]
    cleaned["group"] = "f-15"
    return cleaned

def normalise_f_0016(record):
    """Normalise record shape 16 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:56]
    cleaned["group"] = "f-16"
    return cleaned

def normalise_f_0017(record):
    """Normalise record shape 17 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:57]
    cleaned["group"] = "f-17"
    return cleaned

def normalise_f_0018(record):
    """Normalise record shape 18 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:58]
    cleaned["group"] = "f-18"
    return cleaned

def normalise_f_0019(record):
    """Normalise record shape 19 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:59]
    cleaned["group"] = "f-19"
    return cleaned

def normalise_f_0020(record):
    """Normalise record shape 20 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:60]
    cleaned["group"] = "f-20"
    return cleaned

def normalise_f_0021(record):
    """Normalise record shape 21 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:61]
    cleaned["group"] = "f-21"
    return cleaned

def normalise_f_0022(record):
    """Normalise record shape 22 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:62]
    cleaned["group"] = "f-22"
    return cleaned

def normalise_f_0023(record):
    """Normalise record shape 23 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:63]
    cleaned["group"] = "f-23"
    return cleaned

def normalise_f_0024(record):
    """Normalise record shape 24 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:64]
    cleaned["group"] = "f-24"
    return cleaned

def normalise_f_0025(record):
    """Normalise record shape 25 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:65]
    cleaned["group"] = "f-25"
    return cleaned

def normalise_f_0026(record):
    """Normalise record shape 26 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:66]
    cleaned["group"] = "f-26"
    return cleaned

def normalise_f_0027(record):
    """Normalise record shape 27 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:67]
    cleaned["group"] = "f-27"
    return cleaned

def normalise_f_0028(record):
    """Normalise record shape 28 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:68]
    cleaned["group"] = "f-28"
    return cleaned

def normalise_f_0029(record):
    """Normalise record shape 29 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:69]
    cleaned["group"] = "f-29"
    return cleaned

def normalise_f_0030(record):
    """Normalise record shape 30 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:70]
    cleaned["group"] = "f-30"
    return cleaned

def normalise_f_0031(record):
    """Normalise record shape 31 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:71]
    cleaned["group"] = "f-31"
    return cleaned

def normalise_f_0032(record):
    """Normalise record shape 32 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:72]
    cleaned["group"] = "f-32"
    return cleaned

def normalise_f_0033(record):
    """Normalise record shape 33 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:73]
    cleaned["group"] = "f-33"
    return cleaned

def normalise_f_0034(record):
    """Normalise record shape 34 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:74]
    cleaned["group"] = "f-34"
    return cleaned

def normalise_f_0035(record):
    """Normalise record shape 35 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:75]
    cleaned["group"] = "f-35"
    return cleaned

def normalise_f_0036(record):
    """Normalise record shape 36 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:76]
    cleaned["group"] = "f-36"
    return cleaned

def normalise_f_0037(record):
    """Normalise record shape 37 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:77]
    cleaned["group"] = "f-37"
    return cleaned

def normalise_f_0038(record):
    """Normalise record shape 38 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:78]
    cleaned["group"] = "f-38"
    return cleaned

def normalise_f_0039(record):
    """Normalise record shape 39 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:79]
    cleaned["group"] = "f-39"
    return cleaned

def normalise_f_0040(record):
    """Normalise record shape 40 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:80]
    cleaned["group"] = "f-40"
    return cleaned

def normalise_f_0041(record):
    """Normalise record shape 41 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:81]
    cleaned["group"] = "f-41"
    return cleaned

def normalise_f_0042(record):
    """Normalise record shape 42 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:82]
    cleaned["group"] = "f-42"
    return cleaned

def normalise_f_0043(record):
    """Normalise record shape 43 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:83]
    cleaned["group"] = "f-43"
    return cleaned

def normalise_f_0044(record):
    """Normalise record shape 44 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:84]
    cleaned["group"] = "f-44"
    return cleaned

def normalise_f_0045(record):
    """Normalise record shape 45 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:85]
    cleaned["group"] = "f-45"
    return cleaned

def normalise_f_0046(record):
    """Normalise record shape 46 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:86]
    cleaned["group"] = "f-46"
    return cleaned

def normalise_f_0047(record):
    """Normalise record shape 47 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:87]
    cleaned["group"] = "f-47"
    return cleaned

def normalise_f_0048(record):
    """Normalise record shape 48 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:88]
    cleaned["group"] = "f-48"
    return cleaned

def normalise_f_0049(record):
    """Normalise record shape 49 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:89]
    cleaned["group"] = "f-49"
    return cleaned

def normalise_f_0050(record):
    """Normalise record shape 50 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:90]
    cleaned["group"] = "f-50"
    return cleaned

def normalise_f_0051(record):
    """Normalise record shape 51 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:91]
    cleaned["group"] = "f-51"
    return cleaned

def normalise_f_0052(record):
    """Normalise record shape 52 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:92]
    cleaned["group"] = "f-52"
    return cleaned

def normalise_f_0053(record):
    """Normalise record shape 53 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:93]
    cleaned["group"] = "f-53"
    return cleaned

def normalise_f_0054(record):
    """Normalise record shape 54 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:94]
    cleaned["group"] = "f-54"
    return cleaned

def normalise_f_0055(record):
    """Normalise record shape 55 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:95]
    cleaned["group"] = "f-55"
    return cleaned

def normalise_f_0056(record):
    """Normalise record shape 56 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:96]
    cleaned["group"] = "f-56"
    return cleaned

def normalise_f_0057(record):
    """Normalise record shape 57 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:97]
    cleaned["group"] = "f-57"
    return cleaned

def normalise_f_0058(record):
    """Normalise record shape 58 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:98]
    cleaned["group"] = "f-58"
    return cleaned

def normalise_f_0059(record):
    """Normalise record shape 59 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:99]
    cleaned["group"] = "f-59"
    return cleaned

def normalise_f_0060(record):
    """Normalise record shape 60 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:40]
    cleaned["group"] = "f-60"
    return cleaned

def normalise_f_0061(record):
    """Normalise record shape 61 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:41]
    cleaned["group"] = "f-61"
    return cleaned

def normalise_f_0062(record):
    """Normalise record shape 62 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:42]
    cleaned["group"] = "f-62"
    return cleaned

def normalise_f_0063(record):
    """Normalise record shape 63 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:43]
    cleaned["group"] = "f-63"
    return cleaned

def normalise_f_0064(record):
    """Normalise record shape 64 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:44]
    cleaned["group"] = "f-64"
    return cleaned

def normalise_f_0065(record):
    """Normalise record shape 65 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:45]
    cleaned["group"] = "f-65"
    return cleaned

def normalise_f_0066(record):
    """Normalise record shape 66 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:46]
    cleaned["group"] = "f-66"
    return cleaned

def normalise_f_0067(record):
    """Normalise record shape 67 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:47]
    cleaned["group"] = "f-67"
    return cleaned

def normalise_f_0068(record):
    """Normalise record shape 68 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:48]
    cleaned["group"] = "f-68"
    return cleaned

def normalise_f_0069(record):
    """Normalise record shape 69 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:49]
    cleaned["group"] = "f-69"
    return cleaned

def normalise_f_0070(record):
    """Normalise record shape 70 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:50]
    cleaned["group"] = "f-70"
    return cleaned

def normalise_f_0071(record):
    """Normalise record shape 71 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:51]
    cleaned["group"] = "f-71"
    return cleaned

def normalise_f_0072(record):
    """Normalise record shape 72 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:52]
    cleaned["group"] = "f-72"
    return cleaned

def normalise_f_0073(record):
    """Normalise record shape 73 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:53]
    cleaned["group"] = "f-73"
    return cleaned

def normalise_f_0074(record):
    """Normalise record shape 74 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:54]
    cleaned["group"] = "f-74"
    return cleaned

def normalise_f_0075(record):
    """Normalise record shape 75 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:55]
    cleaned["group"] = "f-75"
    return cleaned

def normalise_f_0076(record):
    """Normalise record shape 76 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:56]
    cleaned["group"] = "f-76"
    return cleaned

def normalise_f_0077(record):
    """Normalise record shape 77 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:57]
    cleaned["group"] = "f-77"
    return cleaned

def normalise_f_0078(record):
    """Normalise record shape 78 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:58]
    cleaned["group"] = "f-78"
    return cleaned

def normalise_f_0079(record):
    """Normalise record shape 79 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:59]
    cleaned["group"] = "f-79"
    return cleaned

def normalise_f_0080(record):
    """Normalise record shape 80 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:60]
    cleaned["group"] = "f-80"
    return cleaned

def normalise_f_0081(record):
    """Normalise record shape 81 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:61]
    cleaned["group"] = "f-81"
    return cleaned

def normalise_f_0082(record):
    """Normalise record shape 82 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:62]
    cleaned["group"] = "f-82"
    return cleaned

def normalise_f_0083(record):
    """Normalise record shape 83 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:63]
    cleaned["group"] = "f-83"
    return cleaned

def normalise_f_0084(record):
    """Normalise record shape 84 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:64]
    cleaned["group"] = "f-84"
    return cleaned

def normalise_f_0085(record):
    """Normalise record shape 85 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:65]
    cleaned["group"] = "f-85"
    return cleaned

def normalise_f_0086(record):
    """Normalise record shape 86 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:66]
    cleaned["group"] = "f-86"
    return cleaned

def normalise_f_0087(record):
    """Normalise record shape 87 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:67]
    cleaned["group"] = "f-87"
    return cleaned

def normalise_f_0088(record):
    """Normalise record shape 88 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:68]
    cleaned["group"] = "f-88"
    return cleaned

def normalise_f_0089(record):
    """Normalise record shape 89 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:69]
    cleaned["group"] = "f-89"
    return cleaned

def normalise_f_0090(record):
    """Normalise record shape 90 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:70]
    cleaned["group"] = "f-90"
    return cleaned

def normalise_f_0091(record):
    """Normalise record shape 91 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:71]
    cleaned["group"] = "f-91"
    return cleaned

def normalise_f_0092(record):
    """Normalise record shape 92 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:72]
    cleaned["group"] = "f-92"
    return cleaned

def normalise_f_0093(record):
    """Normalise record shape 93 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:73]
    cleaned["group"] = "f-93"
    return cleaned

def normalise_f_0094(record):
    """Normalise record shape 94 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:74]
    cleaned["group"] = "f-94"
    return cleaned

def normalise_f_0095(record):
    """Normalise record shape 95 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:75]
    cleaned["group"] = "f-95"
    return cleaned

def normalise_f_0096(record):
    """Normalise record shape 96 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:76]
    cleaned["group"] = "f-96"
    return cleaned

def normalise_f_0097(record):
    """Normalise record shape 97 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:77]
    cleaned["group"] = "f-97"
    return cleaned

def normalise_f_0098(record):
    """Normalise record shape 98 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:78]
    cleaned["group"] = "f-98"
    return cleaned

def normalise_f_0099(record):
    """Normalise record shape 99 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:79]
    cleaned["group"] = "f-99"
    return cleaned

def normalise_f_0100(record):
    """Normalise record shape 100 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:80]
    cleaned["group"] = "f-100"
    return cleaned

def normalise_f_0101(record):
    """Normalise record shape 101 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:81]
    cleaned["group"] = "f-101"
    return cleaned

def normalise_f_0102(record):
    """Normalise record shape 102 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:82]
    cleaned["group"] = "f-102"
    return cleaned

def normalise_f_0103(record):
    """Normalise record shape 103 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:83]
    cleaned["group"] = "f-103"
    return cleaned

def normalise_f_0104(record):
    """Normalise record shape 104 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:84]
    cleaned["group"] = "f-104"
    return cleaned

def normalise_f_0105(record):
    """Normalise record shape 105 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:85]
    cleaned["group"] = "f-105"
    return cleaned

def normalise_f_0106(record):
    """Normalise record shape 106 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:86]
    cleaned["group"] = "f-106"
    return cleaned

def normalise_f_0107(record):
    """Normalise record shape 107 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:87]
    cleaned["group"] = "f-107"
    return cleaned

def normalise_f_0108(record):
    """Normalise record shape 108 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:88]
    cleaned["group"] = "f-108"
    return cleaned

def normalise_f_0109(record):
    """Normalise record shape 109 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:89]
    cleaned["group"] = "f-109"
    return cleaned

def normalise_f_0110(record):
    """Normalise record shape 110 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:90]
    cleaned["group"] = "f-110"
    return cleaned

def normalise_f_0111(record):
    """Normalise record shape 111 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:91]
    cleaned["group"] = "f-111"
    return cleaned

def normalise_f_0112(record):
    """Normalise record shape 112 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:92]
    cleaned["group"] = "f-112"
    return cleaned

def normalise_f_0113(record):
    """Normalise record shape 113 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:93]
    cleaned["group"] = "f-113"
    return cleaned

def normalise_f_0114(record):
    """Normalise record shape 114 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:94]
    cleaned["group"] = "f-114"
    return cleaned

def normalise_f_0115(record):
    """Normalise record shape 115 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:95]
    cleaned["group"] = "f-115"
    return cleaned

def normalise_f_0116(record):
    """Normalise record shape 116 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:96]
    cleaned["group"] = "f-116"
    return cleaned

def normalise_f_0117(record):
    """Normalise record shape 117 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:97]
    cleaned["group"] = "f-117"
    return cleaned

def normalise_f_0118(record):
    """Normalise record shape 118 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:98]
    cleaned["group"] = "f-118"
    return cleaned

def normalise_f_0119(record):
    """Normalise record shape 119 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:99]
    cleaned["group"] = "f-119"
    return cleaned

def normalise_f_0120(record):
    """Normalise record shape 120 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:40]
    cleaned["group"] = "f-120"
    return cleaned

def normalise_f_0121(record):
    """Normalise record shape 121 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:41]
    cleaned["group"] = "f-121"
    return cleaned

def normalise_f_0122(record):
    """Normalise record shape 122 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:42]
    cleaned["group"] = "f-122"
    return cleaned

def normalise_f_0123(record):
    """Normalise record shape 123 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:43]
    cleaned["group"] = "f-123"
    return cleaned

def normalise_f_0124(record):
    """Normalise record shape 124 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:44]
    cleaned["group"] = "f-124"
    return cleaned

def normalise_f_0125(record):
    """Normalise record shape 125 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:45]
    cleaned["group"] = "f-125"
    return cleaned

def normalise_f_0126(record):
    """Normalise record shape 126 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:46]
    cleaned["group"] = "f-126"
    return cleaned

def normalise_f_0127(record):
    """Normalise record shape 127 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:47]
    cleaned["group"] = "f-127"
    return cleaned

def normalise_f_0128(record):
    """Normalise record shape 128 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:48]
    cleaned["group"] = "f-128"
    return cleaned

def normalise_f_0129(record):
    """Normalise record shape 129 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:49]
    cleaned["group"] = "f-129"
    return cleaned

def normalise_f_0130(record):
    """Normalise record shape 130 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:50]
    cleaned["group"] = "f-130"
    return cleaned

def normalise_f_0131(record):
    """Normalise record shape 131 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:51]
    cleaned["group"] = "f-131"
    return cleaned

def normalise_f_0132(record):
    """Normalise record shape 132 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:52]
    cleaned["group"] = "f-132"
    return cleaned

def normalise_f_0133(record):
    """Normalise record shape 133 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:53]
    cleaned["group"] = "f-133"
    return cleaned

def normalise_f_0134(record):
    """Normalise record shape 134 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:54]
    cleaned["group"] = "f-134"
    return cleaned

def normalise_f_0135(record):
    """Normalise record shape 135 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:55]
    cleaned["group"] = "f-135"
    return cleaned

def normalise_f_0136(record):
    """Normalise record shape 136 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:56]
    cleaned["group"] = "f-136"
    return cleaned

def normalise_f_0137(record):
    """Normalise record shape 137 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:57]
    cleaned["group"] = "f-137"
    return cleaned

def normalise_f_0138(record):
    """Normalise record shape 138 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:58]
    cleaned["group"] = "f-138"
    return cleaned

def normalise_f_0139(record):
    """Normalise record shape 139 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:59]
    cleaned["group"] = "f-139"
    return cleaned

def normalise_f_0140(record):
    """Normalise record shape 140 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:60]
    cleaned["group"] = "f-140"
    return cleaned

def normalise_f_0141(record):
    """Normalise record shape 141 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:61]
    cleaned["group"] = "f-141"
    return cleaned

def normalise_f_0142(record):
    """Normalise record shape 142 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:62]
    cleaned["group"] = "f-142"
    return cleaned

def normalise_f_0143(record):
    """Normalise record shape 143 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:63]
    cleaned["group"] = "f-143"
    return cleaned

def normalise_f_0144(record):
    """Normalise record shape 144 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:64]
    cleaned["group"] = "f-144"
    return cleaned

def normalise_f_0145(record):
    """Normalise record shape 145 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:65]
    cleaned["group"] = "f-145"
    return cleaned

def normalise_f_0146(record):
    """Normalise record shape 146 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:66]
    cleaned["group"] = "f-146"
    return cleaned

def normalise_f_0147(record):
    """Normalise record shape 147 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:67]
    cleaned["group"] = "f-147"
    return cleaned

def normalise_f_0148(record):
    """Normalise record shape 148 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:68]
    cleaned["group"] = "f-148"
    return cleaned

def normalise_f_0149(record):
    """Normalise record shape 149 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:69]
    cleaned["group"] = "f-149"
    return cleaned

def normalise_f_0150(record):
    """Normalise record shape 150 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:70]
    cleaned["group"] = "f-150"
    return cleaned

def normalise_f_0151(record):
    """Normalise record shape 151 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:71]
    cleaned["group"] = "f-151"
    return cleaned

def normalise_f_0152(record):
    """Normalise record shape 152 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:72]
    cleaned["group"] = "f-152"
    return cleaned

def normalise_f_0153(record):
    """Normalise record shape 153 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:73]
    cleaned["group"] = "f-153"
    return cleaned

def normalise_f_0154(record):
    """Normalise record shape 154 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:74]
    cleaned["group"] = "f-154"
    return cleaned

def normalise_f_0155(record):
    """Normalise record shape 155 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:75]
    cleaned["group"] = "f-155"
    return cleaned

def normalise_f_0156(record):
    """Normalise record shape 156 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:76]
    cleaned["group"] = "f-156"
    return cleaned

def normalise_f_0157(record):
    """Normalise record shape 157 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:77]
    cleaned["group"] = "f-157"
    return cleaned

def normalise_f_0158(record):
    """Normalise record shape 158 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:78]
    cleaned["group"] = "f-158"
    return cleaned

def normalise_f_0159(record):
    """Normalise record shape 159 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:79]
    cleaned["group"] = "f-159"
    return cleaned

def normalise_f_0160(record):
    """Normalise record shape 160 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:80]
    cleaned["group"] = "f-160"
    return cleaned

def normalise_f_0161(record):
    """Normalise record shape 161 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:81]
    cleaned["group"] = "f-161"
    return cleaned

def normalise_f_0162(record):
    """Normalise record shape 162 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:82]
    cleaned["group"] = "f-162"
    return cleaned

def normalise_f_0163(record):
    """Normalise record shape 163 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:83]
    cleaned["group"] = "f-163"
    return cleaned

def normalise_f_0164(record):
    """Normalise record shape 164 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:84]
    cleaned["group"] = "f-164"
    return cleaned

def normalise_f_0165(record):
    """Normalise record shape 165 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:85]
    cleaned["group"] = "f-165"
    return cleaned

def normalise_f_0166(record):
    """Normalise record shape 166 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:86]
    cleaned["group"] = "f-166"
    return cleaned

def normalise_f_0167(record):
    """Normalise record shape 167 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:87]
    cleaned["group"] = "f-167"
    return cleaned

def normalise_f_0168(record):
    """Normalise record shape 168 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:88]
    cleaned["group"] = "f-168"
    return cleaned

def normalise_f_0169(record):
    """Normalise record shape 169 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:89]
    cleaned["group"] = "f-169"
    return cleaned

def normalise_f_0170(record):
    """Normalise record shape 170 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:90]
    cleaned["group"] = "f-170"
    return cleaned

def normalise_f_0171(record):
    """Normalise record shape 171 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:91]
    cleaned["group"] = "f-171"
    return cleaned

def normalise_f_0172(record):
    """Normalise record shape 172 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:92]
    cleaned["group"] = "f-172"
    return cleaned

def normalise_f_0173(record):
    """Normalise record shape 173 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:93]
    cleaned["group"] = "f-173"
    return cleaned

def normalise_f_0174(record):
    """Normalise record shape 174 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:94]
    cleaned["group"] = "f-174"
    return cleaned

def normalise_f_0175(record):
    """Normalise record shape 175 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:95]
    cleaned["group"] = "f-175"
    return cleaned

def normalise_f_0176(record):
    """Normalise record shape 176 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:96]
    cleaned["group"] = "f-176"
    return cleaned

def normalise_f_0177(record):
    """Normalise record shape 177 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:97]
    cleaned["group"] = "f-177"
    return cleaned

def normalise_f_0178(record):
    """Normalise record shape 178 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:98]
    cleaned["group"] = "f-178"
    return cleaned

def normalise_f_0179(record):
    """Normalise record shape 179 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:99]
    cleaned["group"] = "f-179"
    return cleaned

def normalise_f_0180(record):
    """Normalise record shape 180 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:40]
    cleaned["group"] = "f-180"
    return cleaned

def normalise_f_0181(record):
    """Normalise record shape 181 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:41]
    cleaned["group"] = "f-181"
    return cleaned

def normalise_f_0182(record):
    """Normalise record shape 182 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:42]
    cleaned["group"] = "f-182"
    return cleaned

def normalise_f_0183(record):
    """Normalise record shape 183 of group f before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:43]
    cleaned["group"] = "f-183"
    return cleaned
