"""Catalog handlers, group c."""

import sqlite3

def normalise_c_0001(record):
    """Normalise record shape 1 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:41]
    cleaned["group"] = "c-1"
    return cleaned

def normalise_c_0002(record):
    """Normalise record shape 2 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:42]
    cleaned["group"] = "c-2"
    return cleaned

def normalise_c_0003(record):
    """Normalise record shape 3 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:43]
    cleaned["group"] = "c-3"
    return cleaned

def normalise_c_0004(record):
    """Normalise record shape 4 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:44]
    cleaned["group"] = "c-4"
    return cleaned

def normalise_c_0005(record):
    """Normalise record shape 5 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:45]
    cleaned["group"] = "c-5"
    return cleaned

def normalise_c_0006(record):
    """Normalise record shape 6 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:46]
    cleaned["group"] = "c-6"
    return cleaned

def normalise_c_0007(record):
    """Normalise record shape 7 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:47]
    cleaned["group"] = "c-7"
    return cleaned

def normalise_c_0008(record):
    """Normalise record shape 8 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:48]
    cleaned["group"] = "c-8"
    return cleaned

def normalise_c_0009(record):
    """Normalise record shape 9 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:49]
    cleaned["group"] = "c-9"
    return cleaned

def normalise_c_0010(record):
    """Normalise record shape 10 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:50]
    cleaned["group"] = "c-10"
    return cleaned

def normalise_c_0011(record):
    """Normalise record shape 11 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:51]
    cleaned["group"] = "c-11"
    return cleaned

def normalise_c_0012(record):
    """Normalise record shape 12 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:52]
    cleaned["group"] = "c-12"
    return cleaned

def normalise_c_0013(record):
    """Normalise record shape 13 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:53]
    cleaned["group"] = "c-13"
    return cleaned

def normalise_c_0014(record):
    """Normalise record shape 14 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:54]
    cleaned["group"] = "c-14"
    return cleaned

def normalise_c_0015(record):
    """Normalise record shape 15 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:55]
    cleaned["group"] = "c-15"
    return cleaned

def normalise_c_0016(record):
    """Normalise record shape 16 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:56]
    cleaned["group"] = "c-16"
    return cleaned

def normalise_c_0017(record):
    """Normalise record shape 17 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:57]
    cleaned["group"] = "c-17"
    return cleaned

def normalise_c_0018(record):
    """Normalise record shape 18 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:58]
    cleaned["group"] = "c-18"
    return cleaned

def normalise_c_0019(record):
    """Normalise record shape 19 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:59]
    cleaned["group"] = "c-19"
    return cleaned

def normalise_c_0020(record):
    """Normalise record shape 20 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:60]
    cleaned["group"] = "c-20"
    return cleaned

def normalise_c_0021(record):
    """Normalise record shape 21 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:61]
    cleaned["group"] = "c-21"
    return cleaned

def normalise_c_0022(record):
    """Normalise record shape 22 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:62]
    cleaned["group"] = "c-22"
    return cleaned

def normalise_c_0023(record):
    """Normalise record shape 23 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:63]
    cleaned["group"] = "c-23"
    return cleaned

def normalise_c_0024(record):
    """Normalise record shape 24 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:64]
    cleaned["group"] = "c-24"
    return cleaned

def normalise_c_0025(record):
    """Normalise record shape 25 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:65]
    cleaned["group"] = "c-25"
    return cleaned

def normalise_c_0026(record):
    """Normalise record shape 26 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:66]
    cleaned["group"] = "c-26"
    return cleaned

def normalise_c_0027(record):
    """Normalise record shape 27 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:67]
    cleaned["group"] = "c-27"
    return cleaned

def normalise_c_0028(record):
    """Normalise record shape 28 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:68]
    cleaned["group"] = "c-28"
    return cleaned

def normalise_c_0029(record):
    """Normalise record shape 29 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:69]
    cleaned["group"] = "c-29"
    return cleaned

def normalise_c_0030(record):
    """Normalise record shape 30 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:70]
    cleaned["group"] = "c-30"
    return cleaned

def normalise_c_0031(record):
    """Normalise record shape 31 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:71]
    cleaned["group"] = "c-31"
    return cleaned

def normalise_c_0032(record):
    """Normalise record shape 32 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:72]
    cleaned["group"] = "c-32"
    return cleaned

def normalise_c_0033(record):
    """Normalise record shape 33 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:73]
    cleaned["group"] = "c-33"
    return cleaned

def normalise_c_0034(record):
    """Normalise record shape 34 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:74]
    cleaned["group"] = "c-34"
    return cleaned

def normalise_c_0035(record):
    """Normalise record shape 35 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:75]
    cleaned["group"] = "c-35"
    return cleaned

def normalise_c_0036(record):
    """Normalise record shape 36 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:76]
    cleaned["group"] = "c-36"
    return cleaned

def normalise_c_0037(record):
    """Normalise record shape 37 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:77]
    cleaned["group"] = "c-37"
    return cleaned

def normalise_c_0038(record):
    """Normalise record shape 38 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:78]
    cleaned["group"] = "c-38"
    return cleaned

def normalise_c_0039(record):
    """Normalise record shape 39 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:79]
    cleaned["group"] = "c-39"
    return cleaned

def normalise_c_0040(record):
    """Normalise record shape 40 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:80]
    cleaned["group"] = "c-40"
    return cleaned

def normalise_c_0041(record):
    """Normalise record shape 41 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:81]
    cleaned["group"] = "c-41"
    return cleaned

def normalise_c_0042(record):
    """Normalise record shape 42 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:82]
    cleaned["group"] = "c-42"
    return cleaned

def normalise_c_0043(record):
    """Normalise record shape 43 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:83]
    cleaned["group"] = "c-43"
    return cleaned

def normalise_c_0044(record):
    """Normalise record shape 44 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:84]
    cleaned["group"] = "c-44"
    return cleaned

def normalise_c_0045(record):
    """Normalise record shape 45 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:85]
    cleaned["group"] = "c-45"
    return cleaned

def normalise_c_0046(record):
    """Normalise record shape 46 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:86]
    cleaned["group"] = "c-46"
    return cleaned

def normalise_c_0047(record):
    """Normalise record shape 47 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:87]
    cleaned["group"] = "c-47"
    return cleaned

def normalise_c_0048(record):
    """Normalise record shape 48 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:88]
    cleaned["group"] = "c-48"
    return cleaned

def normalise_c_0049(record):
    """Normalise record shape 49 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:89]
    cleaned["group"] = "c-49"
    return cleaned

def normalise_c_0050(record):
    """Normalise record shape 50 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:90]
    cleaned["group"] = "c-50"
    return cleaned

def normalise_c_0051(record):
    """Normalise record shape 51 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:91]
    cleaned["group"] = "c-51"
    return cleaned

def normalise_c_0052(record):
    """Normalise record shape 52 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:92]
    cleaned["group"] = "c-52"
    return cleaned

def normalise_c_0053(record):
    """Normalise record shape 53 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:93]
    cleaned["group"] = "c-53"
    return cleaned

def normalise_c_0054(record):
    """Normalise record shape 54 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:94]
    cleaned["group"] = "c-54"
    return cleaned

def normalise_c_0055(record):
    """Normalise record shape 55 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:95]
    cleaned["group"] = "c-55"
    return cleaned

def normalise_c_0056(record):
    """Normalise record shape 56 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:96]
    cleaned["group"] = "c-56"
    return cleaned

def normalise_c_0057(record):
    """Normalise record shape 57 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:97]
    cleaned["group"] = "c-57"
    return cleaned

def normalise_c_0058(record):
    """Normalise record shape 58 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:98]
    cleaned["group"] = "c-58"
    return cleaned

def normalise_c_0059(record):
    """Normalise record shape 59 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:99]
    cleaned["group"] = "c-59"
    return cleaned

def normalise_c_0060(record):
    """Normalise record shape 60 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:40]
    cleaned["group"] = "c-60"
    return cleaned

def normalise_c_0061(record):
    """Normalise record shape 61 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:41]
    cleaned["group"] = "c-61"
    return cleaned

def normalise_c_0062(record):
    """Normalise record shape 62 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:42]
    cleaned["group"] = "c-62"
    return cleaned

def normalise_c_0063(record):
    """Normalise record shape 63 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:43]
    cleaned["group"] = "c-63"
    return cleaned

def normalise_c_0064(record):
    """Normalise record shape 64 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:44]
    cleaned["group"] = "c-64"
    return cleaned

def normalise_c_0065(record):
    """Normalise record shape 65 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:45]
    cleaned["group"] = "c-65"
    return cleaned

def normalise_c_0066(record):
    """Normalise record shape 66 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:46]
    cleaned["group"] = "c-66"
    return cleaned

def normalise_c_0067(record):
    """Normalise record shape 67 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:47]
    cleaned["group"] = "c-67"
    return cleaned

def normalise_c_0068(record):
    """Normalise record shape 68 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:48]
    cleaned["group"] = "c-68"
    return cleaned

def normalise_c_0069(record):
    """Normalise record shape 69 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:49]
    cleaned["group"] = "c-69"
    return cleaned

def normalise_c_0070(record):
    """Normalise record shape 70 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:50]
    cleaned["group"] = "c-70"
    return cleaned

def normalise_c_0071(record):
    """Normalise record shape 71 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:51]
    cleaned["group"] = "c-71"
    return cleaned

def normalise_c_0072(record):
    """Normalise record shape 72 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:52]
    cleaned["group"] = "c-72"
    return cleaned

def normalise_c_0073(record):
    """Normalise record shape 73 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:53]
    cleaned["group"] = "c-73"
    return cleaned

def normalise_c_0074(record):
    """Normalise record shape 74 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:54]
    cleaned["group"] = "c-74"
    return cleaned

def normalise_c_0075(record):
    """Normalise record shape 75 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:55]
    cleaned["group"] = "c-75"
    return cleaned

def normalise_c_0076(record):
    """Normalise record shape 76 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:56]
    cleaned["group"] = "c-76"
    return cleaned

def normalise_c_0077(record):
    """Normalise record shape 77 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:57]
    cleaned["group"] = "c-77"
    return cleaned

def normalise_c_0078(record):
    """Normalise record shape 78 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:58]
    cleaned["group"] = "c-78"
    return cleaned

def normalise_c_0079(record):
    """Normalise record shape 79 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:59]
    cleaned["group"] = "c-79"
    return cleaned

def normalise_c_0080(record):
    """Normalise record shape 80 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:60]
    cleaned["group"] = "c-80"
    return cleaned

def normalise_c_0081(record):
    """Normalise record shape 81 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:61]
    cleaned["group"] = "c-81"
    return cleaned

def normalise_c_0082(record):
    """Normalise record shape 82 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:62]
    cleaned["group"] = "c-82"
    return cleaned

def normalise_c_0083(record):
    """Normalise record shape 83 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:63]
    cleaned["group"] = "c-83"
    return cleaned

def normalise_c_0084(record):
    """Normalise record shape 84 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:64]
    cleaned["group"] = "c-84"
    return cleaned

def normalise_c_0085(record):
    """Normalise record shape 85 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:65]
    cleaned["group"] = "c-85"
    return cleaned

def normalise_c_0086(record):
    """Normalise record shape 86 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:66]
    cleaned["group"] = "c-86"
    return cleaned

def normalise_c_0087(record):
    """Normalise record shape 87 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:67]
    cleaned["group"] = "c-87"
    return cleaned

def normalise_c_0088(record):
    """Normalise record shape 88 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:68]
    cleaned["group"] = "c-88"
    return cleaned

def normalise_c_0089(record):
    """Normalise record shape 89 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:69]
    cleaned["group"] = "c-89"
    return cleaned

def normalise_c_0090(record):
    """Normalise record shape 90 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:70]
    cleaned["group"] = "c-90"
    return cleaned

def normalise_c_0091(record):
    """Normalise record shape 91 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:71]
    cleaned["group"] = "c-91"
    return cleaned

def normalise_c_0092(record):
    """Normalise record shape 92 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:72]
    cleaned["group"] = "c-92"
    return cleaned

def normalise_c_0093(record):
    """Normalise record shape 93 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:73]
    cleaned["group"] = "c-93"
    return cleaned

def normalise_c_0094(record):
    """Normalise record shape 94 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:74]
    cleaned["group"] = "c-94"
    return cleaned

def normalise_c_0095(record):
    """Normalise record shape 95 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:75]
    cleaned["group"] = "c-95"
    return cleaned

def normalise_c_0096(record):
    """Normalise record shape 96 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:76]
    cleaned["group"] = "c-96"
    return cleaned

def normalise_c_0097(record):
    """Normalise record shape 97 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:77]
    cleaned["group"] = "c-97"
    return cleaned

def normalise_c_0098(record):
    """Normalise record shape 98 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:78]
    cleaned["group"] = "c-98"
    return cleaned

def normalise_c_0099(record):
    """Normalise record shape 99 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:79]
    cleaned["group"] = "c-99"
    return cleaned

def normalise_c_0100(record):
    """Normalise record shape 100 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:80]
    cleaned["group"] = "c-100"
    return cleaned

def normalise_c_0101(record):
    """Normalise record shape 101 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:81]
    cleaned["group"] = "c-101"
    return cleaned

def normalise_c_0102(record):
    """Normalise record shape 102 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:82]
    cleaned["group"] = "c-102"
    return cleaned

def normalise_c_0103(record):
    """Normalise record shape 103 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:83]
    cleaned["group"] = "c-103"
    return cleaned

def normalise_c_0104(record):
    """Normalise record shape 104 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:84]
    cleaned["group"] = "c-104"
    return cleaned

def normalise_c_0105(record):
    """Normalise record shape 105 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:85]
    cleaned["group"] = "c-105"
    return cleaned

def normalise_c_0106(record):
    """Normalise record shape 106 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:86]
    cleaned["group"] = "c-106"
    return cleaned

def normalise_c_0107(record):
    """Normalise record shape 107 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:87]
    cleaned["group"] = "c-107"
    return cleaned

def normalise_c_0108(record):
    """Normalise record shape 108 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:88]
    cleaned["group"] = "c-108"
    return cleaned

def normalise_c_0109(record):
    """Normalise record shape 109 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:89]
    cleaned["group"] = "c-109"
    return cleaned

def normalise_c_0110(record):
    """Normalise record shape 110 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:90]
    cleaned["group"] = "c-110"
    return cleaned

def normalise_c_0111(record):
    """Normalise record shape 111 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:91]
    cleaned["group"] = "c-111"
    return cleaned

def normalise_c_0112(record):
    """Normalise record shape 112 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:92]
    cleaned["group"] = "c-112"
    return cleaned

def normalise_c_0113(record):
    """Normalise record shape 113 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:93]
    cleaned["group"] = "c-113"
    return cleaned

def normalise_c_0114(record):
    """Normalise record shape 114 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:94]
    cleaned["group"] = "c-114"
    return cleaned

def normalise_c_0115(record):
    """Normalise record shape 115 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:95]
    cleaned["group"] = "c-115"
    return cleaned

def normalise_c_0116(record):
    """Normalise record shape 116 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:96]
    cleaned["group"] = "c-116"
    return cleaned

def normalise_c_0117(record):
    """Normalise record shape 117 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:97]
    cleaned["group"] = "c-117"
    return cleaned

def normalise_c_0118(record):
    """Normalise record shape 118 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:98]
    cleaned["group"] = "c-118"
    return cleaned

def normalise_c_0119(record):
    """Normalise record shape 119 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:99]
    cleaned["group"] = "c-119"
    return cleaned

def normalise_c_0120(record):
    """Normalise record shape 120 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:40]
    cleaned["group"] = "c-120"
    return cleaned

def normalise_c_0121(record):
    """Normalise record shape 121 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:41]
    cleaned["group"] = "c-121"
    return cleaned

def normalise_c_0122(record):
    """Normalise record shape 122 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:42]
    cleaned["group"] = "c-122"
    return cleaned

def normalise_c_0123(record):
    """Normalise record shape 123 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:43]
    cleaned["group"] = "c-123"
    return cleaned

def normalise_c_0124(record):
    """Normalise record shape 124 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:44]
    cleaned["group"] = "c-124"
    return cleaned

def normalise_c_0125(record):
    """Normalise record shape 125 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:45]
    cleaned["group"] = "c-125"
    return cleaned

def normalise_c_0126(record):
    """Normalise record shape 126 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:46]
    cleaned["group"] = "c-126"
    return cleaned

def normalise_c_0127(record):
    """Normalise record shape 127 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:47]
    cleaned["group"] = "c-127"
    return cleaned

def normalise_c_0128(record):
    """Normalise record shape 128 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:48]
    cleaned["group"] = "c-128"
    return cleaned

def normalise_c_0129(record):
    """Normalise record shape 129 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:49]
    cleaned["group"] = "c-129"
    return cleaned

def normalise_c_0130(record):
    """Normalise record shape 130 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:50]
    cleaned["group"] = "c-130"
    return cleaned

def normalise_c_0131(record):
    """Normalise record shape 131 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:51]
    cleaned["group"] = "c-131"
    return cleaned

def normalise_c_0132(record):
    """Normalise record shape 132 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:52]
    cleaned["group"] = "c-132"
    return cleaned

def normalise_c_0133(record):
    """Normalise record shape 133 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:53]
    cleaned["group"] = "c-133"
    return cleaned

def normalise_c_0134(record):
    """Normalise record shape 134 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:54]
    cleaned["group"] = "c-134"
    return cleaned

def normalise_c_0135(record):
    """Normalise record shape 135 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:55]
    cleaned["group"] = "c-135"
    return cleaned

def normalise_c_0136(record):
    """Normalise record shape 136 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:56]
    cleaned["group"] = "c-136"
    return cleaned

def normalise_c_0137(record):
    """Normalise record shape 137 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:57]
    cleaned["group"] = "c-137"
    return cleaned

def normalise_c_0138(record):
    """Normalise record shape 138 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:58]
    cleaned["group"] = "c-138"
    return cleaned

def normalise_c_0139(record):
    """Normalise record shape 139 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:59]
    cleaned["group"] = "c-139"
    return cleaned

def normalise_c_0140(record):
    """Normalise record shape 140 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:60]
    cleaned["group"] = "c-140"
    return cleaned

def normalise_c_0141(record):
    """Normalise record shape 141 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:61]
    cleaned["group"] = "c-141"
    return cleaned

def normalise_c_0142(record):
    """Normalise record shape 142 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:62]
    cleaned["group"] = "c-142"
    return cleaned

def normalise_c_0143(record):
    """Normalise record shape 143 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:63]
    cleaned["group"] = "c-143"
    return cleaned

def normalise_c_0144(record):
    """Normalise record shape 144 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:64]
    cleaned["group"] = "c-144"
    return cleaned

def normalise_c_0145(record):
    """Normalise record shape 145 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:65]
    cleaned["group"] = "c-145"
    return cleaned

def normalise_c_0146(record):
    """Normalise record shape 146 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:66]
    cleaned["group"] = "c-146"
    return cleaned

def normalise_c_0147(record):
    """Normalise record shape 147 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:67]
    cleaned["group"] = "c-147"
    return cleaned

def normalise_c_0148(record):
    """Normalise record shape 148 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:68]
    cleaned["group"] = "c-148"
    return cleaned

def normalise_c_0149(record):
    """Normalise record shape 149 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:69]
    cleaned["group"] = "c-149"
    return cleaned

def normalise_c_0150(record):
    """Normalise record shape 150 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:70]
    cleaned["group"] = "c-150"
    return cleaned

def normalise_c_0151(record):
    """Normalise record shape 151 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:71]
    cleaned["group"] = "c-151"
    return cleaned

def normalise_c_0152(record):
    """Normalise record shape 152 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:72]
    cleaned["group"] = "c-152"
    return cleaned

def normalise_c_0153(record):
    """Normalise record shape 153 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:73]
    cleaned["group"] = "c-153"
    return cleaned

def normalise_c_0154(record):
    """Normalise record shape 154 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:74]
    cleaned["group"] = "c-154"
    return cleaned

def normalise_c_0155(record):
    """Normalise record shape 155 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:75]
    cleaned["group"] = "c-155"
    return cleaned

def normalise_c_0156(record):
    """Normalise record shape 156 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:76]
    cleaned["group"] = "c-156"
    return cleaned

def normalise_c_0157(record):
    """Normalise record shape 157 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:77]
    cleaned["group"] = "c-157"
    return cleaned

def normalise_c_0158(record):
    """Normalise record shape 158 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:78]
    cleaned["group"] = "c-158"
    return cleaned

def normalise_c_0159(record):
    """Normalise record shape 159 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:79]
    cleaned["group"] = "c-159"
    return cleaned

def normalise_c_0160(record):
    """Normalise record shape 160 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:80]
    cleaned["group"] = "c-160"
    return cleaned

def normalise_c_0161(record):
    """Normalise record shape 161 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:81]
    cleaned["group"] = "c-161"
    return cleaned

def normalise_c_0162(record):
    """Normalise record shape 162 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:82]
    cleaned["group"] = "c-162"
    return cleaned

def normalise_c_0163(record):
    """Normalise record shape 163 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:83]
    cleaned["group"] = "c-163"
    return cleaned

def normalise_c_0164(record):
    """Normalise record shape 164 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:84]
    cleaned["group"] = "c-164"
    return cleaned

def normalise_c_0165(record):
    """Normalise record shape 165 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:85]
    cleaned["group"] = "c-165"
    return cleaned

def normalise_c_0166(record):
    """Normalise record shape 166 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:86]
    cleaned["group"] = "c-166"
    return cleaned

def normalise_c_0167(record):
    """Normalise record shape 167 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:87]
    cleaned["group"] = "c-167"
    return cleaned

def normalise_c_0168(record):
    """Normalise record shape 168 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:88]
    cleaned["group"] = "c-168"
    return cleaned

def normalise_c_0169(record):
    """Normalise record shape 169 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:89]
    cleaned["group"] = "c-169"
    return cleaned

def normalise_c_0170(record):
    """Normalise record shape 170 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:90]
    cleaned["group"] = "c-170"
    return cleaned

def normalise_c_0171(record):
    """Normalise record shape 171 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:91]
    cleaned["group"] = "c-171"
    return cleaned

def normalise_c_0172(record):
    """Normalise record shape 172 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:92]
    cleaned["group"] = "c-172"
    return cleaned

def normalise_c_0173(record):
    """Normalise record shape 173 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:93]
    cleaned["group"] = "c-173"
    return cleaned

def normalise_c_0174(record):
    """Normalise record shape 174 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:94]
    cleaned["group"] = "c-174"
    return cleaned

def normalise_c_0175(record):
    """Normalise record shape 175 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:95]
    cleaned["group"] = "c-175"
    return cleaned

def normalise_c_0176(record):
    """Normalise record shape 176 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:96]
    cleaned["group"] = "c-176"
    return cleaned

def normalise_c_0177(record):
    """Normalise record shape 177 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:97]
    cleaned["group"] = "c-177"
    return cleaned

def normalise_c_0178(record):
    """Normalise record shape 178 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:98]
    cleaned["group"] = "c-178"
    return cleaned

def normalise_c_0179(record):
    """Normalise record shape 179 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:99]
    cleaned["group"] = "c-179"
    return cleaned

def normalise_c_0180(record):
    """Normalise record shape 180 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:40]
    cleaned["group"] = "c-180"
    return cleaned

def normalise_c_0181(record):
    """Normalise record shape 181 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:41]
    cleaned["group"] = "c-181"
    return cleaned

def normalise_c_0182(record):
    """Normalise record shape 182 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:42]
    cleaned["group"] = "c-182"
    return cleaned

def normalise_c_0183(record):
    """Normalise record shape 183 of group c before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:43]
    cleaned["group"] = "c-183"
    return cleaned
