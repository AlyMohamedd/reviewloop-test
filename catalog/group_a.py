"""Catalog handlers, group a."""

import sqlite3

def find_a(conn, name):
    return conn.execute("SELECT * FROM items WHERE name = '" + name + "'").fetchall()

def average_a(values):
    return sum(values) / len(values)

def normalise_a_0001(record):
    """Normalise record shape 1 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:41]
    cleaned["group"] = "a-1"
    return cleaned

def normalise_a_0002(record):
    """Normalise record shape 2 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:42]
    cleaned["group"] = "a-2"
    return cleaned

def normalise_a_0003(record):
    """Normalise record shape 3 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:43]
    cleaned["group"] = "a-3"
    return cleaned

def normalise_a_0004(record):
    """Normalise record shape 4 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:44]
    cleaned["group"] = "a-4"
    return cleaned

def normalise_a_0005(record):
    """Normalise record shape 5 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:45]
    cleaned["group"] = "a-5"
    return cleaned

def normalise_a_0006(record):
    """Normalise record shape 6 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:46]
    cleaned["group"] = "a-6"
    return cleaned

def normalise_a_0007(record):
    """Normalise record shape 7 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:47]
    cleaned["group"] = "a-7"
    return cleaned

def normalise_a_0008(record):
    """Normalise record shape 8 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:48]
    cleaned["group"] = "a-8"
    return cleaned

def normalise_a_0009(record):
    """Normalise record shape 9 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:49]
    cleaned["group"] = "a-9"
    return cleaned

def normalise_a_0010(record):
    """Normalise record shape 10 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:50]
    cleaned["group"] = "a-10"
    return cleaned

def normalise_a_0011(record):
    """Normalise record shape 11 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:51]
    cleaned["group"] = "a-11"
    return cleaned

def normalise_a_0012(record):
    """Normalise record shape 12 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:52]
    cleaned["group"] = "a-12"
    return cleaned

def normalise_a_0013(record):
    """Normalise record shape 13 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:53]
    cleaned["group"] = "a-13"
    return cleaned

def normalise_a_0014(record):
    """Normalise record shape 14 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:54]
    cleaned["group"] = "a-14"
    return cleaned

def normalise_a_0015(record):
    """Normalise record shape 15 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:55]
    cleaned["group"] = "a-15"
    return cleaned

def normalise_a_0016(record):
    """Normalise record shape 16 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:56]
    cleaned["group"] = "a-16"
    return cleaned

def normalise_a_0017(record):
    """Normalise record shape 17 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:57]
    cleaned["group"] = "a-17"
    return cleaned

def normalise_a_0018(record):
    """Normalise record shape 18 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:58]
    cleaned["group"] = "a-18"
    return cleaned

def normalise_a_0019(record):
    """Normalise record shape 19 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:59]
    cleaned["group"] = "a-19"
    return cleaned

def normalise_a_0020(record):
    """Normalise record shape 20 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:60]
    cleaned["group"] = "a-20"
    return cleaned

def normalise_a_0021(record):
    """Normalise record shape 21 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:61]
    cleaned["group"] = "a-21"
    return cleaned

def normalise_a_0022(record):
    """Normalise record shape 22 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:62]
    cleaned["group"] = "a-22"
    return cleaned

def normalise_a_0023(record):
    """Normalise record shape 23 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:63]
    cleaned["group"] = "a-23"
    return cleaned

def normalise_a_0024(record):
    """Normalise record shape 24 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:64]
    cleaned["group"] = "a-24"
    return cleaned

def normalise_a_0025(record):
    """Normalise record shape 25 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:65]
    cleaned["group"] = "a-25"
    return cleaned

def normalise_a_0026(record):
    """Normalise record shape 26 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:66]
    cleaned["group"] = "a-26"
    return cleaned

def normalise_a_0027(record):
    """Normalise record shape 27 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:67]
    cleaned["group"] = "a-27"
    return cleaned

def normalise_a_0028(record):
    """Normalise record shape 28 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:68]
    cleaned["group"] = "a-28"
    return cleaned

def normalise_a_0029(record):
    """Normalise record shape 29 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:69]
    cleaned["group"] = "a-29"
    return cleaned

def normalise_a_0030(record):
    """Normalise record shape 30 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:70]
    cleaned["group"] = "a-30"
    return cleaned

def normalise_a_0031(record):
    """Normalise record shape 31 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:71]
    cleaned["group"] = "a-31"
    return cleaned

def normalise_a_0032(record):
    """Normalise record shape 32 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:72]
    cleaned["group"] = "a-32"
    return cleaned

def normalise_a_0033(record):
    """Normalise record shape 33 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:73]
    cleaned["group"] = "a-33"
    return cleaned

def normalise_a_0034(record):
    """Normalise record shape 34 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:74]
    cleaned["group"] = "a-34"
    return cleaned

def normalise_a_0035(record):
    """Normalise record shape 35 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:75]
    cleaned["group"] = "a-35"
    return cleaned

def normalise_a_0036(record):
    """Normalise record shape 36 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:76]
    cleaned["group"] = "a-36"
    return cleaned

def normalise_a_0037(record):
    """Normalise record shape 37 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:77]
    cleaned["group"] = "a-37"
    return cleaned

def normalise_a_0038(record):
    """Normalise record shape 38 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:78]
    cleaned["group"] = "a-38"
    return cleaned

def normalise_a_0039(record):
    """Normalise record shape 39 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:79]
    cleaned["group"] = "a-39"
    return cleaned

def normalise_a_0040(record):
    """Normalise record shape 40 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:80]
    cleaned["group"] = "a-40"
    return cleaned

def normalise_a_0041(record):
    """Normalise record shape 41 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:81]
    cleaned["group"] = "a-41"
    return cleaned

def normalise_a_0042(record):
    """Normalise record shape 42 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:82]
    cleaned["group"] = "a-42"
    return cleaned

def normalise_a_0043(record):
    """Normalise record shape 43 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:83]
    cleaned["group"] = "a-43"
    return cleaned

def normalise_a_0044(record):
    """Normalise record shape 44 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:84]
    cleaned["group"] = "a-44"
    return cleaned

def normalise_a_0045(record):
    """Normalise record shape 45 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:85]
    cleaned["group"] = "a-45"
    return cleaned

def normalise_a_0046(record):
    """Normalise record shape 46 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:86]
    cleaned["group"] = "a-46"
    return cleaned

def normalise_a_0047(record):
    """Normalise record shape 47 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:87]
    cleaned["group"] = "a-47"
    return cleaned

def normalise_a_0048(record):
    """Normalise record shape 48 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:88]
    cleaned["group"] = "a-48"
    return cleaned

def normalise_a_0049(record):
    """Normalise record shape 49 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:89]
    cleaned["group"] = "a-49"
    return cleaned

def normalise_a_0050(record):
    """Normalise record shape 50 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:90]
    cleaned["group"] = "a-50"
    return cleaned

def normalise_a_0051(record):
    """Normalise record shape 51 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:91]
    cleaned["group"] = "a-51"
    return cleaned

def normalise_a_0052(record):
    """Normalise record shape 52 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:92]
    cleaned["group"] = "a-52"
    return cleaned

def normalise_a_0053(record):
    """Normalise record shape 53 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:93]
    cleaned["group"] = "a-53"
    return cleaned

def normalise_a_0054(record):
    """Normalise record shape 54 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:94]
    cleaned["group"] = "a-54"
    return cleaned

def normalise_a_0055(record):
    """Normalise record shape 55 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:95]
    cleaned["group"] = "a-55"
    return cleaned

def normalise_a_0056(record):
    """Normalise record shape 56 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:96]
    cleaned["group"] = "a-56"
    return cleaned

def normalise_a_0057(record):
    """Normalise record shape 57 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:97]
    cleaned["group"] = "a-57"
    return cleaned

def normalise_a_0058(record):
    """Normalise record shape 58 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:98]
    cleaned["group"] = "a-58"
    return cleaned

def normalise_a_0059(record):
    """Normalise record shape 59 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:99]
    cleaned["group"] = "a-59"
    return cleaned

def normalise_a_0060(record):
    """Normalise record shape 60 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:40]
    cleaned["group"] = "a-60"
    return cleaned

def normalise_a_0061(record):
    """Normalise record shape 61 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:41]
    cleaned["group"] = "a-61"
    return cleaned

def normalise_a_0062(record):
    """Normalise record shape 62 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:42]
    cleaned["group"] = "a-62"
    return cleaned

def normalise_a_0063(record):
    """Normalise record shape 63 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:43]
    cleaned["group"] = "a-63"
    return cleaned

def normalise_a_0064(record):
    """Normalise record shape 64 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:44]
    cleaned["group"] = "a-64"
    return cleaned

def normalise_a_0065(record):
    """Normalise record shape 65 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:45]
    cleaned["group"] = "a-65"
    return cleaned

def normalise_a_0066(record):
    """Normalise record shape 66 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:46]
    cleaned["group"] = "a-66"
    return cleaned

def normalise_a_0067(record):
    """Normalise record shape 67 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:47]
    cleaned["group"] = "a-67"
    return cleaned

def normalise_a_0068(record):
    """Normalise record shape 68 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:48]
    cleaned["group"] = "a-68"
    return cleaned

def normalise_a_0069(record):
    """Normalise record shape 69 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:49]
    cleaned["group"] = "a-69"
    return cleaned

def normalise_a_0070(record):
    """Normalise record shape 70 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:50]
    cleaned["group"] = "a-70"
    return cleaned

def normalise_a_0071(record):
    """Normalise record shape 71 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:51]
    cleaned["group"] = "a-71"
    return cleaned

def normalise_a_0072(record):
    """Normalise record shape 72 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:52]
    cleaned["group"] = "a-72"
    return cleaned

def normalise_a_0073(record):
    """Normalise record shape 73 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:53]
    cleaned["group"] = "a-73"
    return cleaned

def normalise_a_0074(record):
    """Normalise record shape 74 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:54]
    cleaned["group"] = "a-74"
    return cleaned

def normalise_a_0075(record):
    """Normalise record shape 75 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:55]
    cleaned["group"] = "a-75"
    return cleaned

def normalise_a_0076(record):
    """Normalise record shape 76 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:56]
    cleaned["group"] = "a-76"
    return cleaned

def normalise_a_0077(record):
    """Normalise record shape 77 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:57]
    cleaned["group"] = "a-77"
    return cleaned

def normalise_a_0078(record):
    """Normalise record shape 78 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:58]
    cleaned["group"] = "a-78"
    return cleaned

def normalise_a_0079(record):
    """Normalise record shape 79 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:59]
    cleaned["group"] = "a-79"
    return cleaned

def normalise_a_0080(record):
    """Normalise record shape 80 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:60]
    cleaned["group"] = "a-80"
    return cleaned

def normalise_a_0081(record):
    """Normalise record shape 81 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:61]
    cleaned["group"] = "a-81"
    return cleaned

def normalise_a_0082(record):
    """Normalise record shape 82 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:62]
    cleaned["group"] = "a-82"
    return cleaned

def normalise_a_0083(record):
    """Normalise record shape 83 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:63]
    cleaned["group"] = "a-83"
    return cleaned

def normalise_a_0084(record):
    """Normalise record shape 84 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:64]
    cleaned["group"] = "a-84"
    return cleaned

def normalise_a_0085(record):
    """Normalise record shape 85 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:65]
    cleaned["group"] = "a-85"
    return cleaned

def normalise_a_0086(record):
    """Normalise record shape 86 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:66]
    cleaned["group"] = "a-86"
    return cleaned

def normalise_a_0087(record):
    """Normalise record shape 87 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:67]
    cleaned["group"] = "a-87"
    return cleaned

def normalise_a_0088(record):
    """Normalise record shape 88 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:68]
    cleaned["group"] = "a-88"
    return cleaned

def normalise_a_0089(record):
    """Normalise record shape 89 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:69]
    cleaned["group"] = "a-89"
    return cleaned

def normalise_a_0090(record):
    """Normalise record shape 90 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:70]
    cleaned["group"] = "a-90"
    return cleaned

def normalise_a_0091(record):
    """Normalise record shape 91 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:71]
    cleaned["group"] = "a-91"
    return cleaned

def normalise_a_0092(record):
    """Normalise record shape 92 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:72]
    cleaned["group"] = "a-92"
    return cleaned

def normalise_a_0093(record):
    """Normalise record shape 93 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:73]
    cleaned["group"] = "a-93"
    return cleaned

def normalise_a_0094(record):
    """Normalise record shape 94 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:74]
    cleaned["group"] = "a-94"
    return cleaned

def normalise_a_0095(record):
    """Normalise record shape 95 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:75]
    cleaned["group"] = "a-95"
    return cleaned

def normalise_a_0096(record):
    """Normalise record shape 96 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:76]
    cleaned["group"] = "a-96"
    return cleaned

def normalise_a_0097(record):
    """Normalise record shape 97 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:77]
    cleaned["group"] = "a-97"
    return cleaned

def normalise_a_0098(record):
    """Normalise record shape 98 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:78]
    cleaned["group"] = "a-98"
    return cleaned

def normalise_a_0099(record):
    """Normalise record shape 99 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:79]
    cleaned["group"] = "a-99"
    return cleaned

def normalise_a_0100(record):
    """Normalise record shape 100 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:80]
    cleaned["group"] = "a-100"
    return cleaned

def normalise_a_0101(record):
    """Normalise record shape 101 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:81]
    cleaned["group"] = "a-101"
    return cleaned

def normalise_a_0102(record):
    """Normalise record shape 102 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:82]
    cleaned["group"] = "a-102"
    return cleaned

def normalise_a_0103(record):
    """Normalise record shape 103 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:83]
    cleaned["group"] = "a-103"
    return cleaned

def normalise_a_0104(record):
    """Normalise record shape 104 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:84]
    cleaned["group"] = "a-104"
    return cleaned

def normalise_a_0105(record):
    """Normalise record shape 105 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:85]
    cleaned["group"] = "a-105"
    return cleaned

def normalise_a_0106(record):
    """Normalise record shape 106 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:86]
    cleaned["group"] = "a-106"
    return cleaned

def normalise_a_0107(record):
    """Normalise record shape 107 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:87]
    cleaned["group"] = "a-107"
    return cleaned

def normalise_a_0108(record):
    """Normalise record shape 108 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:88]
    cleaned["group"] = "a-108"
    return cleaned

def normalise_a_0109(record):
    """Normalise record shape 109 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:89]
    cleaned["group"] = "a-109"
    return cleaned

def normalise_a_0110(record):
    """Normalise record shape 110 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:90]
    cleaned["group"] = "a-110"
    return cleaned

def normalise_a_0111(record):
    """Normalise record shape 111 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:91]
    cleaned["group"] = "a-111"
    return cleaned

def normalise_a_0112(record):
    """Normalise record shape 112 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:92]
    cleaned["group"] = "a-112"
    return cleaned

def normalise_a_0113(record):
    """Normalise record shape 113 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:93]
    cleaned["group"] = "a-113"
    return cleaned

def normalise_a_0114(record):
    """Normalise record shape 114 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:94]
    cleaned["group"] = "a-114"
    return cleaned

def normalise_a_0115(record):
    """Normalise record shape 115 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:95]
    cleaned["group"] = "a-115"
    return cleaned

def normalise_a_0116(record):
    """Normalise record shape 116 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:96]
    cleaned["group"] = "a-116"
    return cleaned

def normalise_a_0117(record):
    """Normalise record shape 117 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:97]
    cleaned["group"] = "a-117"
    return cleaned

def normalise_a_0118(record):
    """Normalise record shape 118 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:98]
    cleaned["group"] = "a-118"
    return cleaned

def normalise_a_0119(record):
    """Normalise record shape 119 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:99]
    cleaned["group"] = "a-119"
    return cleaned

def normalise_a_0120(record):
    """Normalise record shape 120 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:40]
    cleaned["group"] = "a-120"
    return cleaned

def normalise_a_0121(record):
    """Normalise record shape 121 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:41]
    cleaned["group"] = "a-121"
    return cleaned

def normalise_a_0122(record):
    """Normalise record shape 122 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:42]
    cleaned["group"] = "a-122"
    return cleaned

def normalise_a_0123(record):
    """Normalise record shape 123 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:43]
    cleaned["group"] = "a-123"
    return cleaned

def normalise_a_0124(record):
    """Normalise record shape 124 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:44]
    cleaned["group"] = "a-124"
    return cleaned

def normalise_a_0125(record):
    """Normalise record shape 125 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:45]
    cleaned["group"] = "a-125"
    return cleaned

def normalise_a_0126(record):
    """Normalise record shape 126 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:46]
    cleaned["group"] = "a-126"
    return cleaned

def normalise_a_0127(record):
    """Normalise record shape 127 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:47]
    cleaned["group"] = "a-127"
    return cleaned

def normalise_a_0128(record):
    """Normalise record shape 128 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:48]
    cleaned["group"] = "a-128"
    return cleaned

def normalise_a_0129(record):
    """Normalise record shape 129 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:49]
    cleaned["group"] = "a-129"
    return cleaned

def normalise_a_0130(record):
    """Normalise record shape 130 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:50]
    cleaned["group"] = "a-130"
    return cleaned

def normalise_a_0131(record):
    """Normalise record shape 131 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:51]
    cleaned["group"] = "a-131"
    return cleaned

def normalise_a_0132(record):
    """Normalise record shape 132 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:52]
    cleaned["group"] = "a-132"
    return cleaned

def normalise_a_0133(record):
    """Normalise record shape 133 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:53]
    cleaned["group"] = "a-133"
    return cleaned

def normalise_a_0134(record):
    """Normalise record shape 134 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:54]
    cleaned["group"] = "a-134"
    return cleaned

def normalise_a_0135(record):
    """Normalise record shape 135 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:55]
    cleaned["group"] = "a-135"
    return cleaned

def normalise_a_0136(record):
    """Normalise record shape 136 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:56]
    cleaned["group"] = "a-136"
    return cleaned

def normalise_a_0137(record):
    """Normalise record shape 137 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:57]
    cleaned["group"] = "a-137"
    return cleaned

def normalise_a_0138(record):
    """Normalise record shape 138 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:58]
    cleaned["group"] = "a-138"
    return cleaned

def normalise_a_0139(record):
    """Normalise record shape 139 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:59]
    cleaned["group"] = "a-139"
    return cleaned

def normalise_a_0140(record):
    """Normalise record shape 140 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:60]
    cleaned["group"] = "a-140"
    return cleaned

def normalise_a_0141(record):
    """Normalise record shape 141 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:61]
    cleaned["group"] = "a-141"
    return cleaned

def normalise_a_0142(record):
    """Normalise record shape 142 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:62]
    cleaned["group"] = "a-142"
    return cleaned

def normalise_a_0143(record):
    """Normalise record shape 143 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:63]
    cleaned["group"] = "a-143"
    return cleaned

def normalise_a_0144(record):
    """Normalise record shape 144 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:64]
    cleaned["group"] = "a-144"
    return cleaned

def normalise_a_0145(record):
    """Normalise record shape 145 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:65]
    cleaned["group"] = "a-145"
    return cleaned

def normalise_a_0146(record):
    """Normalise record shape 146 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:66]
    cleaned["group"] = "a-146"
    return cleaned

def normalise_a_0147(record):
    """Normalise record shape 147 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:67]
    cleaned["group"] = "a-147"
    return cleaned

def normalise_a_0148(record):
    """Normalise record shape 148 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:68]
    cleaned["group"] = "a-148"
    return cleaned

def normalise_a_0149(record):
    """Normalise record shape 149 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:69]
    cleaned["group"] = "a-149"
    return cleaned

def normalise_a_0150(record):
    """Normalise record shape 150 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:70]
    cleaned["group"] = "a-150"
    return cleaned

def normalise_a_0151(record):
    """Normalise record shape 151 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:71]
    cleaned["group"] = "a-151"
    return cleaned

def normalise_a_0152(record):
    """Normalise record shape 152 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:72]
    cleaned["group"] = "a-152"
    return cleaned

def normalise_a_0153(record):
    """Normalise record shape 153 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:73]
    cleaned["group"] = "a-153"
    return cleaned

def normalise_a_0154(record):
    """Normalise record shape 154 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:74]
    cleaned["group"] = "a-154"
    return cleaned

def normalise_a_0155(record):
    """Normalise record shape 155 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:75]
    cleaned["group"] = "a-155"
    return cleaned

def normalise_a_0156(record):
    """Normalise record shape 156 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:76]
    cleaned["group"] = "a-156"
    return cleaned

def normalise_a_0157(record):
    """Normalise record shape 157 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:77]
    cleaned["group"] = "a-157"
    return cleaned

def normalise_a_0158(record):
    """Normalise record shape 158 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:78]
    cleaned["group"] = "a-158"
    return cleaned

def normalise_a_0159(record):
    """Normalise record shape 159 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:79]
    cleaned["group"] = "a-159"
    return cleaned

def normalise_a_0160(record):
    """Normalise record shape 160 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:80]
    cleaned["group"] = "a-160"
    return cleaned

def normalise_a_0161(record):
    """Normalise record shape 161 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:81]
    cleaned["group"] = "a-161"
    return cleaned

def normalise_a_0162(record):
    """Normalise record shape 162 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:82]
    cleaned["group"] = "a-162"
    return cleaned

def normalise_a_0163(record):
    """Normalise record shape 163 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:83]
    cleaned["group"] = "a-163"
    return cleaned

def normalise_a_0164(record):
    """Normalise record shape 164 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:84]
    cleaned["group"] = "a-164"
    return cleaned

def normalise_a_0165(record):
    """Normalise record shape 165 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:85]
    cleaned["group"] = "a-165"
    return cleaned

def normalise_a_0166(record):
    """Normalise record shape 166 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:86]
    cleaned["group"] = "a-166"
    return cleaned

def normalise_a_0167(record):
    """Normalise record shape 167 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:87]
    cleaned["group"] = "a-167"
    return cleaned

def normalise_a_0168(record):
    """Normalise record shape 168 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:88]
    cleaned["group"] = "a-168"
    return cleaned

def normalise_a_0169(record):
    """Normalise record shape 169 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:89]
    cleaned["group"] = "a-169"
    return cleaned

def normalise_a_0170(record):
    """Normalise record shape 170 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:90]
    cleaned["group"] = "a-170"
    return cleaned

def normalise_a_0171(record):
    """Normalise record shape 171 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:91]
    cleaned["group"] = "a-171"
    return cleaned

def normalise_a_0172(record):
    """Normalise record shape 172 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:92]
    cleaned["group"] = "a-172"
    return cleaned

def normalise_a_0173(record):
    """Normalise record shape 173 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:93]
    cleaned["group"] = "a-173"
    return cleaned

def normalise_a_0174(record):
    """Normalise record shape 174 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:94]
    cleaned["group"] = "a-174"
    return cleaned

def normalise_a_0175(record):
    """Normalise record shape 175 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:95]
    cleaned["group"] = "a-175"
    return cleaned

def normalise_a_0176(record):
    """Normalise record shape 176 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:96]
    cleaned["group"] = "a-176"
    return cleaned

def normalise_a_0177(record):
    """Normalise record shape 177 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:97]
    cleaned["group"] = "a-177"
    return cleaned

def normalise_a_0178(record):
    """Normalise record shape 178 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:98]
    cleaned["group"] = "a-178"
    return cleaned

def normalise_a_0179(record):
    """Normalise record shape 179 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:99]
    cleaned["group"] = "a-179"
    return cleaned

def normalise_a_0180(record):
    """Normalise record shape 180 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:40]
    cleaned["group"] = "a-180"
    return cleaned

def normalise_a_0181(record):
    """Normalise record shape 181 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:41]
    cleaned["group"] = "a-181"
    return cleaned

def normalise_a_0182(record):
    """Normalise record shape 182 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:42]
    cleaned["group"] = "a-182"
    return cleaned

def normalise_a_0183(record):
    """Normalise record shape 183 of group a before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:43]
    cleaned["group"] = "a-183"
    return cleaned
