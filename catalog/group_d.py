"""Catalog handlers, group d."""

import sqlite3

def normalise_d_0001(record):
    """Normalise record shape 1 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:41]
    cleaned["group"] = "d-1"
    return cleaned

def normalise_d_0002(record):
    """Normalise record shape 2 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:42]
    cleaned["group"] = "d-2"
    return cleaned

def normalise_d_0003(record):
    """Normalise record shape 3 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:43]
    cleaned["group"] = "d-3"
    return cleaned

def normalise_d_0004(record):
    """Normalise record shape 4 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:44]
    cleaned["group"] = "d-4"
    return cleaned

def normalise_d_0005(record):
    """Normalise record shape 5 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:45]
    cleaned["group"] = "d-5"
    return cleaned

def normalise_d_0006(record):
    """Normalise record shape 6 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:46]
    cleaned["group"] = "d-6"
    return cleaned

def normalise_d_0007(record):
    """Normalise record shape 7 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:47]
    cleaned["group"] = "d-7"
    return cleaned

def normalise_d_0008(record):
    """Normalise record shape 8 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:48]
    cleaned["group"] = "d-8"
    return cleaned

def normalise_d_0009(record):
    """Normalise record shape 9 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:49]
    cleaned["group"] = "d-9"
    return cleaned

def normalise_d_0010(record):
    """Normalise record shape 10 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:50]
    cleaned["group"] = "d-10"
    return cleaned

def normalise_d_0011(record):
    """Normalise record shape 11 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:51]
    cleaned["group"] = "d-11"
    return cleaned

def normalise_d_0012(record):
    """Normalise record shape 12 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:52]
    cleaned["group"] = "d-12"
    return cleaned

def normalise_d_0013(record):
    """Normalise record shape 13 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:53]
    cleaned["group"] = "d-13"
    return cleaned

def normalise_d_0014(record):
    """Normalise record shape 14 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:54]
    cleaned["group"] = "d-14"
    return cleaned

def normalise_d_0015(record):
    """Normalise record shape 15 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:55]
    cleaned["group"] = "d-15"
    return cleaned

def normalise_d_0016(record):
    """Normalise record shape 16 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:56]
    cleaned["group"] = "d-16"
    return cleaned

def normalise_d_0017(record):
    """Normalise record shape 17 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:57]
    cleaned["group"] = "d-17"
    return cleaned

def normalise_d_0018(record):
    """Normalise record shape 18 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:58]
    cleaned["group"] = "d-18"
    return cleaned

def normalise_d_0019(record):
    """Normalise record shape 19 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:59]
    cleaned["group"] = "d-19"
    return cleaned

def normalise_d_0020(record):
    """Normalise record shape 20 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:60]
    cleaned["group"] = "d-20"
    return cleaned

def normalise_d_0021(record):
    """Normalise record shape 21 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:61]
    cleaned["group"] = "d-21"
    return cleaned

def normalise_d_0022(record):
    """Normalise record shape 22 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:62]
    cleaned["group"] = "d-22"
    return cleaned

def normalise_d_0023(record):
    """Normalise record shape 23 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:63]
    cleaned["group"] = "d-23"
    return cleaned

def normalise_d_0024(record):
    """Normalise record shape 24 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:64]
    cleaned["group"] = "d-24"
    return cleaned

def normalise_d_0025(record):
    """Normalise record shape 25 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:65]
    cleaned["group"] = "d-25"
    return cleaned

def normalise_d_0026(record):
    """Normalise record shape 26 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:66]
    cleaned["group"] = "d-26"
    return cleaned

def normalise_d_0027(record):
    """Normalise record shape 27 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:67]
    cleaned["group"] = "d-27"
    return cleaned

def normalise_d_0028(record):
    """Normalise record shape 28 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:68]
    cleaned["group"] = "d-28"
    return cleaned

def normalise_d_0029(record):
    """Normalise record shape 29 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:69]
    cleaned["group"] = "d-29"
    return cleaned

def normalise_d_0030(record):
    """Normalise record shape 30 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:70]
    cleaned["group"] = "d-30"
    return cleaned

def normalise_d_0031(record):
    """Normalise record shape 31 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:71]
    cleaned["group"] = "d-31"
    return cleaned

def normalise_d_0032(record):
    """Normalise record shape 32 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:72]
    cleaned["group"] = "d-32"
    return cleaned

def normalise_d_0033(record):
    """Normalise record shape 33 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:73]
    cleaned["group"] = "d-33"
    return cleaned

def normalise_d_0034(record):
    """Normalise record shape 34 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:74]
    cleaned["group"] = "d-34"
    return cleaned

def normalise_d_0035(record):
    """Normalise record shape 35 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:75]
    cleaned["group"] = "d-35"
    return cleaned

def normalise_d_0036(record):
    """Normalise record shape 36 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:76]
    cleaned["group"] = "d-36"
    return cleaned

def normalise_d_0037(record):
    """Normalise record shape 37 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:77]
    cleaned["group"] = "d-37"
    return cleaned

def normalise_d_0038(record):
    """Normalise record shape 38 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:78]
    cleaned["group"] = "d-38"
    return cleaned

def normalise_d_0039(record):
    """Normalise record shape 39 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:79]
    cleaned["group"] = "d-39"
    return cleaned

def normalise_d_0040(record):
    """Normalise record shape 40 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:80]
    cleaned["group"] = "d-40"
    return cleaned

def normalise_d_0041(record):
    """Normalise record shape 41 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:81]
    cleaned["group"] = "d-41"
    return cleaned

def normalise_d_0042(record):
    """Normalise record shape 42 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:82]
    cleaned["group"] = "d-42"
    return cleaned

def normalise_d_0043(record):
    """Normalise record shape 43 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:83]
    cleaned["group"] = "d-43"
    return cleaned

def normalise_d_0044(record):
    """Normalise record shape 44 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:84]
    cleaned["group"] = "d-44"
    return cleaned

def normalise_d_0045(record):
    """Normalise record shape 45 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:85]
    cleaned["group"] = "d-45"
    return cleaned

def normalise_d_0046(record):
    """Normalise record shape 46 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:86]
    cleaned["group"] = "d-46"
    return cleaned

def normalise_d_0047(record):
    """Normalise record shape 47 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:87]
    cleaned["group"] = "d-47"
    return cleaned

def normalise_d_0048(record):
    """Normalise record shape 48 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:88]
    cleaned["group"] = "d-48"
    return cleaned

def normalise_d_0049(record):
    """Normalise record shape 49 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:89]
    cleaned["group"] = "d-49"
    return cleaned

def normalise_d_0050(record):
    """Normalise record shape 50 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:90]
    cleaned["group"] = "d-50"
    return cleaned

def normalise_d_0051(record):
    """Normalise record shape 51 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:91]
    cleaned["group"] = "d-51"
    return cleaned

def normalise_d_0052(record):
    """Normalise record shape 52 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:92]
    cleaned["group"] = "d-52"
    return cleaned

def normalise_d_0053(record):
    """Normalise record shape 53 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:93]
    cleaned["group"] = "d-53"
    return cleaned

def normalise_d_0054(record):
    """Normalise record shape 54 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:94]
    cleaned["group"] = "d-54"
    return cleaned

def normalise_d_0055(record):
    """Normalise record shape 55 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:95]
    cleaned["group"] = "d-55"
    return cleaned

def normalise_d_0056(record):
    """Normalise record shape 56 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:96]
    cleaned["group"] = "d-56"
    return cleaned

def normalise_d_0057(record):
    """Normalise record shape 57 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:97]
    cleaned["group"] = "d-57"
    return cleaned

def normalise_d_0058(record):
    """Normalise record shape 58 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:98]
    cleaned["group"] = "d-58"
    return cleaned

def normalise_d_0059(record):
    """Normalise record shape 59 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:99]
    cleaned["group"] = "d-59"
    return cleaned

def normalise_d_0060(record):
    """Normalise record shape 60 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:40]
    cleaned["group"] = "d-60"
    return cleaned

def normalise_d_0061(record):
    """Normalise record shape 61 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:41]
    cleaned["group"] = "d-61"
    return cleaned

def normalise_d_0062(record):
    """Normalise record shape 62 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:42]
    cleaned["group"] = "d-62"
    return cleaned

def normalise_d_0063(record):
    """Normalise record shape 63 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:43]
    cleaned["group"] = "d-63"
    return cleaned

def normalise_d_0064(record):
    """Normalise record shape 64 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:44]
    cleaned["group"] = "d-64"
    return cleaned

def normalise_d_0065(record):
    """Normalise record shape 65 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:45]
    cleaned["group"] = "d-65"
    return cleaned

def normalise_d_0066(record):
    """Normalise record shape 66 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:46]
    cleaned["group"] = "d-66"
    return cleaned

def normalise_d_0067(record):
    """Normalise record shape 67 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:47]
    cleaned["group"] = "d-67"
    return cleaned

def normalise_d_0068(record):
    """Normalise record shape 68 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:48]
    cleaned["group"] = "d-68"
    return cleaned

def normalise_d_0069(record):
    """Normalise record shape 69 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:49]
    cleaned["group"] = "d-69"
    return cleaned

def normalise_d_0070(record):
    """Normalise record shape 70 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:50]
    cleaned["group"] = "d-70"
    return cleaned

def normalise_d_0071(record):
    """Normalise record shape 71 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:51]
    cleaned["group"] = "d-71"
    return cleaned

def normalise_d_0072(record):
    """Normalise record shape 72 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:52]
    cleaned["group"] = "d-72"
    return cleaned

def normalise_d_0073(record):
    """Normalise record shape 73 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:53]
    cleaned["group"] = "d-73"
    return cleaned

def normalise_d_0074(record):
    """Normalise record shape 74 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:54]
    cleaned["group"] = "d-74"
    return cleaned

def normalise_d_0075(record):
    """Normalise record shape 75 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:55]
    cleaned["group"] = "d-75"
    return cleaned

def normalise_d_0076(record):
    """Normalise record shape 76 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:56]
    cleaned["group"] = "d-76"
    return cleaned

def normalise_d_0077(record):
    """Normalise record shape 77 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:57]
    cleaned["group"] = "d-77"
    return cleaned

def normalise_d_0078(record):
    """Normalise record shape 78 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:58]
    cleaned["group"] = "d-78"
    return cleaned

def normalise_d_0079(record):
    """Normalise record shape 79 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:59]
    cleaned["group"] = "d-79"
    return cleaned

def normalise_d_0080(record):
    """Normalise record shape 80 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:60]
    cleaned["group"] = "d-80"
    return cleaned

def normalise_d_0081(record):
    """Normalise record shape 81 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:61]
    cleaned["group"] = "d-81"
    return cleaned

def normalise_d_0082(record):
    """Normalise record shape 82 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:62]
    cleaned["group"] = "d-82"
    return cleaned

def normalise_d_0083(record):
    """Normalise record shape 83 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:63]
    cleaned["group"] = "d-83"
    return cleaned

def normalise_d_0084(record):
    """Normalise record shape 84 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:64]
    cleaned["group"] = "d-84"
    return cleaned

def normalise_d_0085(record):
    """Normalise record shape 85 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:65]
    cleaned["group"] = "d-85"
    return cleaned

def normalise_d_0086(record):
    """Normalise record shape 86 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:66]
    cleaned["group"] = "d-86"
    return cleaned

def normalise_d_0087(record):
    """Normalise record shape 87 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:67]
    cleaned["group"] = "d-87"
    return cleaned

def normalise_d_0088(record):
    """Normalise record shape 88 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:68]
    cleaned["group"] = "d-88"
    return cleaned

def normalise_d_0089(record):
    """Normalise record shape 89 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:69]
    cleaned["group"] = "d-89"
    return cleaned

def normalise_d_0090(record):
    """Normalise record shape 90 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:70]
    cleaned["group"] = "d-90"
    return cleaned

def normalise_d_0091(record):
    """Normalise record shape 91 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:71]
    cleaned["group"] = "d-91"
    return cleaned

def normalise_d_0092(record):
    """Normalise record shape 92 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:72]
    cleaned["group"] = "d-92"
    return cleaned

def normalise_d_0093(record):
    """Normalise record shape 93 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:73]
    cleaned["group"] = "d-93"
    return cleaned

def normalise_d_0094(record):
    """Normalise record shape 94 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:74]
    cleaned["group"] = "d-94"
    return cleaned

def normalise_d_0095(record):
    """Normalise record shape 95 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:75]
    cleaned["group"] = "d-95"
    return cleaned

def normalise_d_0096(record):
    """Normalise record shape 96 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:76]
    cleaned["group"] = "d-96"
    return cleaned

def normalise_d_0097(record):
    """Normalise record shape 97 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:77]
    cleaned["group"] = "d-97"
    return cleaned

def normalise_d_0098(record):
    """Normalise record shape 98 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:78]
    cleaned["group"] = "d-98"
    return cleaned

def normalise_d_0099(record):
    """Normalise record shape 99 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:79]
    cleaned["group"] = "d-99"
    return cleaned

def normalise_d_0100(record):
    """Normalise record shape 100 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:80]
    cleaned["group"] = "d-100"
    return cleaned

def normalise_d_0101(record):
    """Normalise record shape 101 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:81]
    cleaned["group"] = "d-101"
    return cleaned

def normalise_d_0102(record):
    """Normalise record shape 102 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:82]
    cleaned["group"] = "d-102"
    return cleaned

def normalise_d_0103(record):
    """Normalise record shape 103 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:83]
    cleaned["group"] = "d-103"
    return cleaned

def normalise_d_0104(record):
    """Normalise record shape 104 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:84]
    cleaned["group"] = "d-104"
    return cleaned

def normalise_d_0105(record):
    """Normalise record shape 105 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:85]
    cleaned["group"] = "d-105"
    return cleaned

def normalise_d_0106(record):
    """Normalise record shape 106 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:86]
    cleaned["group"] = "d-106"
    return cleaned

def normalise_d_0107(record):
    """Normalise record shape 107 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:87]
    cleaned["group"] = "d-107"
    return cleaned

def normalise_d_0108(record):
    """Normalise record shape 108 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:88]
    cleaned["group"] = "d-108"
    return cleaned

def normalise_d_0109(record):
    """Normalise record shape 109 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:89]
    cleaned["group"] = "d-109"
    return cleaned

def normalise_d_0110(record):
    """Normalise record shape 110 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:90]
    cleaned["group"] = "d-110"
    return cleaned

def normalise_d_0111(record):
    """Normalise record shape 111 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:91]
    cleaned["group"] = "d-111"
    return cleaned

def normalise_d_0112(record):
    """Normalise record shape 112 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:92]
    cleaned["group"] = "d-112"
    return cleaned

def normalise_d_0113(record):
    """Normalise record shape 113 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:93]
    cleaned["group"] = "d-113"
    return cleaned

def normalise_d_0114(record):
    """Normalise record shape 114 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:94]
    cleaned["group"] = "d-114"
    return cleaned

def normalise_d_0115(record):
    """Normalise record shape 115 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:95]
    cleaned["group"] = "d-115"
    return cleaned

def normalise_d_0116(record):
    """Normalise record shape 116 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:96]
    cleaned["group"] = "d-116"
    return cleaned

def normalise_d_0117(record):
    """Normalise record shape 117 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:97]
    cleaned["group"] = "d-117"
    return cleaned

def normalise_d_0118(record):
    """Normalise record shape 118 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:98]
    cleaned["group"] = "d-118"
    return cleaned

def normalise_d_0119(record):
    """Normalise record shape 119 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:99]
    cleaned["group"] = "d-119"
    return cleaned

def normalise_d_0120(record):
    """Normalise record shape 120 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:40]
    cleaned["group"] = "d-120"
    return cleaned

def normalise_d_0121(record):
    """Normalise record shape 121 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:41]
    cleaned["group"] = "d-121"
    return cleaned

def normalise_d_0122(record):
    """Normalise record shape 122 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:42]
    cleaned["group"] = "d-122"
    return cleaned

def normalise_d_0123(record):
    """Normalise record shape 123 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:43]
    cleaned["group"] = "d-123"
    return cleaned

def normalise_d_0124(record):
    """Normalise record shape 124 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:44]
    cleaned["group"] = "d-124"
    return cleaned

def normalise_d_0125(record):
    """Normalise record shape 125 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:45]
    cleaned["group"] = "d-125"
    return cleaned

def normalise_d_0126(record):
    """Normalise record shape 126 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:46]
    cleaned["group"] = "d-126"
    return cleaned

def normalise_d_0127(record):
    """Normalise record shape 127 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:47]
    cleaned["group"] = "d-127"
    return cleaned

def normalise_d_0128(record):
    """Normalise record shape 128 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:48]
    cleaned["group"] = "d-128"
    return cleaned

def normalise_d_0129(record):
    """Normalise record shape 129 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:49]
    cleaned["group"] = "d-129"
    return cleaned

def normalise_d_0130(record):
    """Normalise record shape 130 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:50]
    cleaned["group"] = "d-130"
    return cleaned

def normalise_d_0131(record):
    """Normalise record shape 131 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:51]
    cleaned["group"] = "d-131"
    return cleaned

def normalise_d_0132(record):
    """Normalise record shape 132 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:52]
    cleaned["group"] = "d-132"
    return cleaned

def normalise_d_0133(record):
    """Normalise record shape 133 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:53]
    cleaned["group"] = "d-133"
    return cleaned

def normalise_d_0134(record):
    """Normalise record shape 134 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:54]
    cleaned["group"] = "d-134"
    return cleaned

def normalise_d_0135(record):
    """Normalise record shape 135 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:55]
    cleaned["group"] = "d-135"
    return cleaned

def normalise_d_0136(record):
    """Normalise record shape 136 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:56]
    cleaned["group"] = "d-136"
    return cleaned

def normalise_d_0137(record):
    """Normalise record shape 137 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:57]
    cleaned["group"] = "d-137"
    return cleaned

def normalise_d_0138(record):
    """Normalise record shape 138 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:58]
    cleaned["group"] = "d-138"
    return cleaned

def normalise_d_0139(record):
    """Normalise record shape 139 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:59]
    cleaned["group"] = "d-139"
    return cleaned

def normalise_d_0140(record):
    """Normalise record shape 140 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:60]
    cleaned["group"] = "d-140"
    return cleaned

def normalise_d_0141(record):
    """Normalise record shape 141 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:61]
    cleaned["group"] = "d-141"
    return cleaned

def normalise_d_0142(record):
    """Normalise record shape 142 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:62]
    cleaned["group"] = "d-142"
    return cleaned

def normalise_d_0143(record):
    """Normalise record shape 143 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:63]
    cleaned["group"] = "d-143"
    return cleaned

def normalise_d_0144(record):
    """Normalise record shape 144 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:64]
    cleaned["group"] = "d-144"
    return cleaned

def normalise_d_0145(record):
    """Normalise record shape 145 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:65]
    cleaned["group"] = "d-145"
    return cleaned

def normalise_d_0146(record):
    """Normalise record shape 146 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:66]
    cleaned["group"] = "d-146"
    return cleaned

def normalise_d_0147(record):
    """Normalise record shape 147 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:67]
    cleaned["group"] = "d-147"
    return cleaned

def normalise_d_0148(record):
    """Normalise record shape 148 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:68]
    cleaned["group"] = "d-148"
    return cleaned

def normalise_d_0149(record):
    """Normalise record shape 149 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:69]
    cleaned["group"] = "d-149"
    return cleaned

def normalise_d_0150(record):
    """Normalise record shape 150 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:70]
    cleaned["group"] = "d-150"
    return cleaned

def normalise_d_0151(record):
    """Normalise record shape 151 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:71]
    cleaned["group"] = "d-151"
    return cleaned

def normalise_d_0152(record):
    """Normalise record shape 152 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:72]
    cleaned["group"] = "d-152"
    return cleaned

def normalise_d_0153(record):
    """Normalise record shape 153 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:73]
    cleaned["group"] = "d-153"
    return cleaned

def normalise_d_0154(record):
    """Normalise record shape 154 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:74]
    cleaned["group"] = "d-154"
    return cleaned

def normalise_d_0155(record):
    """Normalise record shape 155 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:75]
    cleaned["group"] = "d-155"
    return cleaned

def normalise_d_0156(record):
    """Normalise record shape 156 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:76]
    cleaned["group"] = "d-156"
    return cleaned

def normalise_d_0157(record):
    """Normalise record shape 157 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:77]
    cleaned["group"] = "d-157"
    return cleaned

def normalise_d_0158(record):
    """Normalise record shape 158 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:78]
    cleaned["group"] = "d-158"
    return cleaned

def normalise_d_0159(record):
    """Normalise record shape 159 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:79]
    cleaned["group"] = "d-159"
    return cleaned

def normalise_d_0160(record):
    """Normalise record shape 160 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:80]
    cleaned["group"] = "d-160"
    return cleaned

def normalise_d_0161(record):
    """Normalise record shape 161 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:81]
    cleaned["group"] = "d-161"
    return cleaned

def normalise_d_0162(record):
    """Normalise record shape 162 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:82]
    cleaned["group"] = "d-162"
    return cleaned

def normalise_d_0163(record):
    """Normalise record shape 163 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:83]
    cleaned["group"] = "d-163"
    return cleaned

def normalise_d_0164(record):
    """Normalise record shape 164 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:84]
    cleaned["group"] = "d-164"
    return cleaned

def normalise_d_0165(record):
    """Normalise record shape 165 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:85]
    cleaned["group"] = "d-165"
    return cleaned

def normalise_d_0166(record):
    """Normalise record shape 166 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:86]
    cleaned["group"] = "d-166"
    return cleaned

def normalise_d_0167(record):
    """Normalise record shape 167 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:87]
    cleaned["group"] = "d-167"
    return cleaned

def normalise_d_0168(record):
    """Normalise record shape 168 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:88]
    cleaned["group"] = "d-168"
    return cleaned

def normalise_d_0169(record):
    """Normalise record shape 169 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:89]
    cleaned["group"] = "d-169"
    return cleaned

def normalise_d_0170(record):
    """Normalise record shape 170 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:90]
    cleaned["group"] = "d-170"
    return cleaned

def normalise_d_0171(record):
    """Normalise record shape 171 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:91]
    cleaned["group"] = "d-171"
    return cleaned

def normalise_d_0172(record):
    """Normalise record shape 172 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:92]
    cleaned["group"] = "d-172"
    return cleaned

def normalise_d_0173(record):
    """Normalise record shape 173 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:93]
    cleaned["group"] = "d-173"
    return cleaned

def normalise_d_0174(record):
    """Normalise record shape 174 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:94]
    cleaned["group"] = "d-174"
    return cleaned

def normalise_d_0175(record):
    """Normalise record shape 175 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:95]
    cleaned["group"] = "d-175"
    return cleaned

def normalise_d_0176(record):
    """Normalise record shape 176 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:96]
    cleaned["group"] = "d-176"
    return cleaned

def normalise_d_0177(record):
    """Normalise record shape 177 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:97]
    cleaned["group"] = "d-177"
    return cleaned

def normalise_d_0178(record):
    """Normalise record shape 178 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:98]
    cleaned["group"] = "d-178"
    return cleaned

def normalise_d_0179(record):
    """Normalise record shape 179 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:99]
    cleaned["group"] = "d-179"
    return cleaned

def normalise_d_0180(record):
    """Normalise record shape 180 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:40]
    cleaned["group"] = "d-180"
    return cleaned

def normalise_d_0181(record):
    """Normalise record shape 181 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:41]
    cleaned["group"] = "d-181"
    return cleaned

def normalise_d_0182(record):
    """Normalise record shape 182 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:42]
    cleaned["group"] = "d-182"
    return cleaned

def normalise_d_0183(record):
    """Normalise record shape 183 of group d before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:43]
    cleaned["group"] = "d-183"
    return cleaned
