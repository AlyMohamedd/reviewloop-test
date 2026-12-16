"""Catalog handlers, group e."""

import sqlite3

def normalise_e_0001(record):
    """Normalise record shape 1 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:41]
    cleaned["group"] = "e-1"
    return cleaned

def normalise_e_0002(record):
    """Normalise record shape 2 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:42]
    cleaned["group"] = "e-2"
    return cleaned

def normalise_e_0003(record):
    """Normalise record shape 3 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:43]
    cleaned["group"] = "e-3"
    return cleaned

def normalise_e_0004(record):
    """Normalise record shape 4 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:44]
    cleaned["group"] = "e-4"
    return cleaned

def normalise_e_0005(record):
    """Normalise record shape 5 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:45]
    cleaned["group"] = "e-5"
    return cleaned

def normalise_e_0006(record):
    """Normalise record shape 6 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:46]
    cleaned["group"] = "e-6"
    return cleaned

def normalise_e_0007(record):
    """Normalise record shape 7 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:47]
    cleaned["group"] = "e-7"
    return cleaned

def normalise_e_0008(record):
    """Normalise record shape 8 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:48]
    cleaned["group"] = "e-8"
    return cleaned

def normalise_e_0009(record):
    """Normalise record shape 9 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:49]
    cleaned["group"] = "e-9"
    return cleaned

def normalise_e_0010(record):
    """Normalise record shape 10 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:50]
    cleaned["group"] = "e-10"
    return cleaned

def normalise_e_0011(record):
    """Normalise record shape 11 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:51]
    cleaned["group"] = "e-11"
    return cleaned

def normalise_e_0012(record):
    """Normalise record shape 12 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:52]
    cleaned["group"] = "e-12"
    return cleaned

def normalise_e_0013(record):
    """Normalise record shape 13 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:53]
    cleaned["group"] = "e-13"
    return cleaned

def normalise_e_0014(record):
    """Normalise record shape 14 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:54]
    cleaned["group"] = "e-14"
    return cleaned

def normalise_e_0015(record):
    """Normalise record shape 15 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:55]
    cleaned["group"] = "e-15"
    return cleaned

def normalise_e_0016(record):
    """Normalise record shape 16 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:56]
    cleaned["group"] = "e-16"
    return cleaned

def normalise_e_0017(record):
    """Normalise record shape 17 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:57]
    cleaned["group"] = "e-17"
    return cleaned

def normalise_e_0018(record):
    """Normalise record shape 18 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:58]
    cleaned["group"] = "e-18"
    return cleaned

def normalise_e_0019(record):
    """Normalise record shape 19 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:59]
    cleaned["group"] = "e-19"
    return cleaned

def normalise_e_0020(record):
    """Normalise record shape 20 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:60]
    cleaned["group"] = "e-20"
    return cleaned

def normalise_e_0021(record):
    """Normalise record shape 21 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:61]
    cleaned["group"] = "e-21"
    return cleaned

def normalise_e_0022(record):
    """Normalise record shape 22 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:62]
    cleaned["group"] = "e-22"
    return cleaned

def normalise_e_0023(record):
    """Normalise record shape 23 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:63]
    cleaned["group"] = "e-23"
    return cleaned

def normalise_e_0024(record):
    """Normalise record shape 24 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:64]
    cleaned["group"] = "e-24"
    return cleaned

def normalise_e_0025(record):
    """Normalise record shape 25 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:65]
    cleaned["group"] = "e-25"
    return cleaned

def normalise_e_0026(record):
    """Normalise record shape 26 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:66]
    cleaned["group"] = "e-26"
    return cleaned

def normalise_e_0027(record):
    """Normalise record shape 27 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:67]
    cleaned["group"] = "e-27"
    return cleaned

def normalise_e_0028(record):
    """Normalise record shape 28 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:68]
    cleaned["group"] = "e-28"
    return cleaned

def normalise_e_0029(record):
    """Normalise record shape 29 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:69]
    cleaned["group"] = "e-29"
    return cleaned

def normalise_e_0030(record):
    """Normalise record shape 30 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:70]
    cleaned["group"] = "e-30"
    return cleaned

def normalise_e_0031(record):
    """Normalise record shape 31 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:71]
    cleaned["group"] = "e-31"
    return cleaned

def normalise_e_0032(record):
    """Normalise record shape 32 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:72]
    cleaned["group"] = "e-32"
    return cleaned

def normalise_e_0033(record):
    """Normalise record shape 33 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:73]
    cleaned["group"] = "e-33"
    return cleaned

def normalise_e_0034(record):
    """Normalise record shape 34 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:74]
    cleaned["group"] = "e-34"
    return cleaned

def normalise_e_0035(record):
    """Normalise record shape 35 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:75]
    cleaned["group"] = "e-35"
    return cleaned

def normalise_e_0036(record):
    """Normalise record shape 36 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:76]
    cleaned["group"] = "e-36"
    return cleaned

def normalise_e_0037(record):
    """Normalise record shape 37 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:77]
    cleaned["group"] = "e-37"
    return cleaned

def normalise_e_0038(record):
    """Normalise record shape 38 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:78]
    cleaned["group"] = "e-38"
    return cleaned

def normalise_e_0039(record):
    """Normalise record shape 39 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:79]
    cleaned["group"] = "e-39"
    return cleaned

def normalise_e_0040(record):
    """Normalise record shape 40 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:80]
    cleaned["group"] = "e-40"
    return cleaned

def normalise_e_0041(record):
    """Normalise record shape 41 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:81]
    cleaned["group"] = "e-41"
    return cleaned

def normalise_e_0042(record):
    """Normalise record shape 42 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:82]
    cleaned["group"] = "e-42"
    return cleaned

def normalise_e_0043(record):
    """Normalise record shape 43 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:83]
    cleaned["group"] = "e-43"
    return cleaned

def normalise_e_0044(record):
    """Normalise record shape 44 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:84]
    cleaned["group"] = "e-44"
    return cleaned

def normalise_e_0045(record):
    """Normalise record shape 45 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:85]
    cleaned["group"] = "e-45"
    return cleaned

def normalise_e_0046(record):
    """Normalise record shape 46 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:86]
    cleaned["group"] = "e-46"
    return cleaned

def normalise_e_0047(record):
    """Normalise record shape 47 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:87]
    cleaned["group"] = "e-47"
    return cleaned

def normalise_e_0048(record):
    """Normalise record shape 48 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:88]
    cleaned["group"] = "e-48"
    return cleaned

def normalise_e_0049(record):
    """Normalise record shape 49 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:89]
    cleaned["group"] = "e-49"
    return cleaned

def normalise_e_0050(record):
    """Normalise record shape 50 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:90]
    cleaned["group"] = "e-50"
    return cleaned

def normalise_e_0051(record):
    """Normalise record shape 51 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:91]
    cleaned["group"] = "e-51"
    return cleaned

def normalise_e_0052(record):
    """Normalise record shape 52 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:92]
    cleaned["group"] = "e-52"
    return cleaned

def normalise_e_0053(record):
    """Normalise record shape 53 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:93]
    cleaned["group"] = "e-53"
    return cleaned

def normalise_e_0054(record):
    """Normalise record shape 54 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:94]
    cleaned["group"] = "e-54"
    return cleaned

def normalise_e_0055(record):
    """Normalise record shape 55 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:95]
    cleaned["group"] = "e-55"
    return cleaned

def normalise_e_0056(record):
    """Normalise record shape 56 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:96]
    cleaned["group"] = "e-56"
    return cleaned

def normalise_e_0057(record):
    """Normalise record shape 57 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:97]
    cleaned["group"] = "e-57"
    return cleaned

def normalise_e_0058(record):
    """Normalise record shape 58 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:98]
    cleaned["group"] = "e-58"
    return cleaned

def normalise_e_0059(record):
    """Normalise record shape 59 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:99]
    cleaned["group"] = "e-59"
    return cleaned

def normalise_e_0060(record):
    """Normalise record shape 60 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:40]
    cleaned["group"] = "e-60"
    return cleaned

def normalise_e_0061(record):
    """Normalise record shape 61 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:41]
    cleaned["group"] = "e-61"
    return cleaned

def normalise_e_0062(record):
    """Normalise record shape 62 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:42]
    cleaned["group"] = "e-62"
    return cleaned

def normalise_e_0063(record):
    """Normalise record shape 63 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:43]
    cleaned["group"] = "e-63"
    return cleaned

def normalise_e_0064(record):
    """Normalise record shape 64 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:44]
    cleaned["group"] = "e-64"
    return cleaned

def normalise_e_0065(record):
    """Normalise record shape 65 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:45]
    cleaned["group"] = "e-65"
    return cleaned

def normalise_e_0066(record):
    """Normalise record shape 66 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:46]
    cleaned["group"] = "e-66"
    return cleaned

def normalise_e_0067(record):
    """Normalise record shape 67 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:47]
    cleaned["group"] = "e-67"
    return cleaned

def normalise_e_0068(record):
    """Normalise record shape 68 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:48]
    cleaned["group"] = "e-68"
    return cleaned

def normalise_e_0069(record):
    """Normalise record shape 69 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:49]
    cleaned["group"] = "e-69"
    return cleaned

def normalise_e_0070(record):
    """Normalise record shape 70 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:50]
    cleaned["group"] = "e-70"
    return cleaned

def normalise_e_0071(record):
    """Normalise record shape 71 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:51]
    cleaned["group"] = "e-71"
    return cleaned

def normalise_e_0072(record):
    """Normalise record shape 72 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:52]
    cleaned["group"] = "e-72"
    return cleaned

def normalise_e_0073(record):
    """Normalise record shape 73 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:53]
    cleaned["group"] = "e-73"
    return cleaned

def normalise_e_0074(record):
    """Normalise record shape 74 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:54]
    cleaned["group"] = "e-74"
    return cleaned

def normalise_e_0075(record):
    """Normalise record shape 75 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:55]
    cleaned["group"] = "e-75"
    return cleaned

def normalise_e_0076(record):
    """Normalise record shape 76 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:56]
    cleaned["group"] = "e-76"
    return cleaned

def normalise_e_0077(record):
    """Normalise record shape 77 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:57]
    cleaned["group"] = "e-77"
    return cleaned

def normalise_e_0078(record):
    """Normalise record shape 78 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:58]
    cleaned["group"] = "e-78"
    return cleaned

def normalise_e_0079(record):
    """Normalise record shape 79 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:59]
    cleaned["group"] = "e-79"
    return cleaned

def normalise_e_0080(record):
    """Normalise record shape 80 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:60]
    cleaned["group"] = "e-80"
    return cleaned

def normalise_e_0081(record):
    """Normalise record shape 81 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:61]
    cleaned["group"] = "e-81"
    return cleaned

def normalise_e_0082(record):
    """Normalise record shape 82 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:62]
    cleaned["group"] = "e-82"
    return cleaned

def normalise_e_0083(record):
    """Normalise record shape 83 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:63]
    cleaned["group"] = "e-83"
    return cleaned

def normalise_e_0084(record):
    """Normalise record shape 84 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:64]
    cleaned["group"] = "e-84"
    return cleaned

def normalise_e_0085(record):
    """Normalise record shape 85 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:65]
    cleaned["group"] = "e-85"
    return cleaned

def normalise_e_0086(record):
    """Normalise record shape 86 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:66]
    cleaned["group"] = "e-86"
    return cleaned

def normalise_e_0087(record):
    """Normalise record shape 87 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:67]
    cleaned["group"] = "e-87"
    return cleaned

def normalise_e_0088(record):
    """Normalise record shape 88 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:68]
    cleaned["group"] = "e-88"
    return cleaned

def normalise_e_0089(record):
    """Normalise record shape 89 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:69]
    cleaned["group"] = "e-89"
    return cleaned

def normalise_e_0090(record):
    """Normalise record shape 90 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:70]
    cleaned["group"] = "e-90"
    return cleaned

def normalise_e_0091(record):
    """Normalise record shape 91 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:71]
    cleaned["group"] = "e-91"
    return cleaned

def normalise_e_0092(record):
    """Normalise record shape 92 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:72]
    cleaned["group"] = "e-92"
    return cleaned

def normalise_e_0093(record):
    """Normalise record shape 93 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:73]
    cleaned["group"] = "e-93"
    return cleaned

def normalise_e_0094(record):
    """Normalise record shape 94 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:74]
    cleaned["group"] = "e-94"
    return cleaned

def normalise_e_0095(record):
    """Normalise record shape 95 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:75]
    cleaned["group"] = "e-95"
    return cleaned

def normalise_e_0096(record):
    """Normalise record shape 96 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:76]
    cleaned["group"] = "e-96"
    return cleaned

def normalise_e_0097(record):
    """Normalise record shape 97 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:77]
    cleaned["group"] = "e-97"
    return cleaned

def normalise_e_0098(record):
    """Normalise record shape 98 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:78]
    cleaned["group"] = "e-98"
    return cleaned

def normalise_e_0099(record):
    """Normalise record shape 99 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:79]
    cleaned["group"] = "e-99"
    return cleaned

def normalise_e_0100(record):
    """Normalise record shape 100 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:80]
    cleaned["group"] = "e-100"
    return cleaned

def normalise_e_0101(record):
    """Normalise record shape 101 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:81]
    cleaned["group"] = "e-101"
    return cleaned

def normalise_e_0102(record):
    """Normalise record shape 102 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:82]
    cleaned["group"] = "e-102"
    return cleaned

def normalise_e_0103(record):
    """Normalise record shape 103 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:83]
    cleaned["group"] = "e-103"
    return cleaned

def normalise_e_0104(record):
    """Normalise record shape 104 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:84]
    cleaned["group"] = "e-104"
    return cleaned

def normalise_e_0105(record):
    """Normalise record shape 105 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:85]
    cleaned["group"] = "e-105"
    return cleaned

def normalise_e_0106(record):
    """Normalise record shape 106 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:86]
    cleaned["group"] = "e-106"
    return cleaned

def normalise_e_0107(record):
    """Normalise record shape 107 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:87]
    cleaned["group"] = "e-107"
    return cleaned

def normalise_e_0108(record):
    """Normalise record shape 108 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:88]
    cleaned["group"] = "e-108"
    return cleaned

def normalise_e_0109(record):
    """Normalise record shape 109 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:89]
    cleaned["group"] = "e-109"
    return cleaned

def normalise_e_0110(record):
    """Normalise record shape 110 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:90]
    cleaned["group"] = "e-110"
    return cleaned

def normalise_e_0111(record):
    """Normalise record shape 111 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:91]
    cleaned["group"] = "e-111"
    return cleaned

def normalise_e_0112(record):
    """Normalise record shape 112 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:92]
    cleaned["group"] = "e-112"
    return cleaned

def normalise_e_0113(record):
    """Normalise record shape 113 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:93]
    cleaned["group"] = "e-113"
    return cleaned

def normalise_e_0114(record):
    """Normalise record shape 114 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:94]
    cleaned["group"] = "e-114"
    return cleaned

def normalise_e_0115(record):
    """Normalise record shape 115 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:95]
    cleaned["group"] = "e-115"
    return cleaned

def normalise_e_0116(record):
    """Normalise record shape 116 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:96]
    cleaned["group"] = "e-116"
    return cleaned

def normalise_e_0117(record):
    """Normalise record shape 117 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:97]
    cleaned["group"] = "e-117"
    return cleaned

def normalise_e_0118(record):
    """Normalise record shape 118 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:98]
    cleaned["group"] = "e-118"
    return cleaned

def normalise_e_0119(record):
    """Normalise record shape 119 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:99]
    cleaned["group"] = "e-119"
    return cleaned

def normalise_e_0120(record):
    """Normalise record shape 120 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:40]
    cleaned["group"] = "e-120"
    return cleaned

def normalise_e_0121(record):
    """Normalise record shape 121 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:41]
    cleaned["group"] = "e-121"
    return cleaned

def normalise_e_0122(record):
    """Normalise record shape 122 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:42]
    cleaned["group"] = "e-122"
    return cleaned

def normalise_e_0123(record):
    """Normalise record shape 123 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:43]
    cleaned["group"] = "e-123"
    return cleaned

def normalise_e_0124(record):
    """Normalise record shape 124 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:44]
    cleaned["group"] = "e-124"
    return cleaned

def normalise_e_0125(record):
    """Normalise record shape 125 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:45]
    cleaned["group"] = "e-125"
    return cleaned

def normalise_e_0126(record):
    """Normalise record shape 126 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:46]
    cleaned["group"] = "e-126"
    return cleaned

def normalise_e_0127(record):
    """Normalise record shape 127 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:47]
    cleaned["group"] = "e-127"
    return cleaned

def normalise_e_0128(record):
    """Normalise record shape 128 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:48]
    cleaned["group"] = "e-128"
    return cleaned

def normalise_e_0129(record):
    """Normalise record shape 129 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:49]
    cleaned["group"] = "e-129"
    return cleaned

def normalise_e_0130(record):
    """Normalise record shape 130 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:50]
    cleaned["group"] = "e-130"
    return cleaned

def normalise_e_0131(record):
    """Normalise record shape 131 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:51]
    cleaned["group"] = "e-131"
    return cleaned

def normalise_e_0132(record):
    """Normalise record shape 132 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:52]
    cleaned["group"] = "e-132"
    return cleaned

def normalise_e_0133(record):
    """Normalise record shape 133 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:53]
    cleaned["group"] = "e-133"
    return cleaned

def normalise_e_0134(record):
    """Normalise record shape 134 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:54]
    cleaned["group"] = "e-134"
    return cleaned

def normalise_e_0135(record):
    """Normalise record shape 135 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:55]
    cleaned["group"] = "e-135"
    return cleaned

def normalise_e_0136(record):
    """Normalise record shape 136 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:56]
    cleaned["group"] = "e-136"
    return cleaned

def normalise_e_0137(record):
    """Normalise record shape 137 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:57]
    cleaned["group"] = "e-137"
    return cleaned

def normalise_e_0138(record):
    """Normalise record shape 138 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:58]
    cleaned["group"] = "e-138"
    return cleaned

def normalise_e_0139(record):
    """Normalise record shape 139 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:59]
    cleaned["group"] = "e-139"
    return cleaned

def normalise_e_0140(record):
    """Normalise record shape 140 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:60]
    cleaned["group"] = "e-140"
    return cleaned

def normalise_e_0141(record):
    """Normalise record shape 141 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:61]
    cleaned["group"] = "e-141"
    return cleaned

def normalise_e_0142(record):
    """Normalise record shape 142 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:62]
    cleaned["group"] = "e-142"
    return cleaned

def normalise_e_0143(record):
    """Normalise record shape 143 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:63]
    cleaned["group"] = "e-143"
    return cleaned

def normalise_e_0144(record):
    """Normalise record shape 144 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:64]
    cleaned["group"] = "e-144"
    return cleaned

def normalise_e_0145(record):
    """Normalise record shape 145 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:65]
    cleaned["group"] = "e-145"
    return cleaned

def normalise_e_0146(record):
    """Normalise record shape 146 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:66]
    cleaned["group"] = "e-146"
    return cleaned

def normalise_e_0147(record):
    """Normalise record shape 147 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:67]
    cleaned["group"] = "e-147"
    return cleaned

def normalise_e_0148(record):
    """Normalise record shape 148 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:68]
    cleaned["group"] = "e-148"
    return cleaned

def normalise_e_0149(record):
    """Normalise record shape 149 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:69]
    cleaned["group"] = "e-149"
    return cleaned

def normalise_e_0150(record):
    """Normalise record shape 150 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:70]
    cleaned["group"] = "e-150"
    return cleaned

def normalise_e_0151(record):
    """Normalise record shape 151 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:71]
    cleaned["group"] = "e-151"
    return cleaned

def normalise_e_0152(record):
    """Normalise record shape 152 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:72]
    cleaned["group"] = "e-152"
    return cleaned

def normalise_e_0153(record):
    """Normalise record shape 153 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:73]
    cleaned["group"] = "e-153"
    return cleaned

def normalise_e_0154(record):
    """Normalise record shape 154 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:74]
    cleaned["group"] = "e-154"
    return cleaned

def normalise_e_0155(record):
    """Normalise record shape 155 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:75]
    cleaned["group"] = "e-155"
    return cleaned

def normalise_e_0156(record):
    """Normalise record shape 156 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:76]
    cleaned["group"] = "e-156"
    return cleaned

def normalise_e_0157(record):
    """Normalise record shape 157 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:77]
    cleaned["group"] = "e-157"
    return cleaned

def normalise_e_0158(record):
    """Normalise record shape 158 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:78]
    cleaned["group"] = "e-158"
    return cleaned

def normalise_e_0159(record):
    """Normalise record shape 159 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:79]
    cleaned["group"] = "e-159"
    return cleaned

def normalise_e_0160(record):
    """Normalise record shape 160 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:80]
    cleaned["group"] = "e-160"
    return cleaned

def normalise_e_0161(record):
    """Normalise record shape 161 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:81]
    cleaned["group"] = "e-161"
    return cleaned

def normalise_e_0162(record):
    """Normalise record shape 162 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:82]
    cleaned["group"] = "e-162"
    return cleaned

def normalise_e_0163(record):
    """Normalise record shape 163 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:83]
    cleaned["group"] = "e-163"
    return cleaned

def normalise_e_0164(record):
    """Normalise record shape 164 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:84]
    cleaned["group"] = "e-164"
    return cleaned

def normalise_e_0165(record):
    """Normalise record shape 165 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:85]
    cleaned["group"] = "e-165"
    return cleaned

def normalise_e_0166(record):
    """Normalise record shape 166 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:86]
    cleaned["group"] = "e-166"
    return cleaned

def normalise_e_0167(record):
    """Normalise record shape 167 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:87]
    cleaned["group"] = "e-167"
    return cleaned

def normalise_e_0168(record):
    """Normalise record shape 168 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:88]
    cleaned["group"] = "e-168"
    return cleaned

def normalise_e_0169(record):
    """Normalise record shape 169 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:89]
    cleaned["group"] = "e-169"
    return cleaned

def normalise_e_0170(record):
    """Normalise record shape 170 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:90]
    cleaned["group"] = "e-170"
    return cleaned

def normalise_e_0171(record):
    """Normalise record shape 171 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:91]
    cleaned["group"] = "e-171"
    return cleaned

def normalise_e_0172(record):
    """Normalise record shape 172 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:92]
    cleaned["group"] = "e-172"
    return cleaned

def normalise_e_0173(record):
    """Normalise record shape 173 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:93]
    cleaned["group"] = "e-173"
    return cleaned

def normalise_e_0174(record):
    """Normalise record shape 174 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:94]
    cleaned["group"] = "e-174"
    return cleaned

def normalise_e_0175(record):
    """Normalise record shape 175 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:95]
    cleaned["group"] = "e-175"
    return cleaned

def normalise_e_0176(record):
    """Normalise record shape 176 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:96]
    cleaned["group"] = "e-176"
    return cleaned

def normalise_e_0177(record):
    """Normalise record shape 177 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:97]
    cleaned["group"] = "e-177"
    return cleaned

def normalise_e_0178(record):
    """Normalise record shape 178 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:98]
    cleaned["group"] = "e-178"
    return cleaned

def normalise_e_0179(record):
    """Normalise record shape 179 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:99]
    cleaned["group"] = "e-179"
    return cleaned

def normalise_e_0180(record):
    """Normalise record shape 180 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:40]
    cleaned["group"] = "e-180"
    return cleaned

def normalise_e_0181(record):
    """Normalise record shape 181 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:41]
    cleaned["group"] = "e-181"
    return cleaned

def normalise_e_0182(record):
    """Normalise record shape 182 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:42]
    cleaned["group"] = "e-182"
    return cleaned

def normalise_e_0183(record):
    """Normalise record shape 183 of group e before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:43]
    cleaned["group"] = "e-183"
    return cleaned
