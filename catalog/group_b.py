"""Catalog handlers, group b."""

import sqlite3

def normalise_b_0001(record):
    """Normalise record shape 1 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:41]
    cleaned["group"] = "b-1"
    return cleaned

def normalise_b_0002(record):
    """Normalise record shape 2 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:42]
    cleaned["group"] = "b-2"
    return cleaned

def normalise_b_0003(record):
    """Normalise record shape 3 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:43]
    cleaned["group"] = "b-3"
    return cleaned

def normalise_b_0004(record):
    """Normalise record shape 4 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:44]
    cleaned["group"] = "b-4"
    return cleaned

def normalise_b_0005(record):
    """Normalise record shape 5 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:45]
    cleaned["group"] = "b-5"
    return cleaned

def normalise_b_0006(record):
    """Normalise record shape 6 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:46]
    cleaned["group"] = "b-6"
    return cleaned

def normalise_b_0007(record):
    """Normalise record shape 7 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:47]
    cleaned["group"] = "b-7"
    return cleaned

def normalise_b_0008(record):
    """Normalise record shape 8 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:48]
    cleaned["group"] = "b-8"
    return cleaned

def normalise_b_0009(record):
    """Normalise record shape 9 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:49]
    cleaned["group"] = "b-9"
    return cleaned

def normalise_b_0010(record):
    """Normalise record shape 10 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:50]
    cleaned["group"] = "b-10"
    return cleaned

def normalise_b_0011(record):
    """Normalise record shape 11 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:51]
    cleaned["group"] = "b-11"
    return cleaned

def normalise_b_0012(record):
    """Normalise record shape 12 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:52]
    cleaned["group"] = "b-12"
    return cleaned

def normalise_b_0013(record):
    """Normalise record shape 13 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:53]
    cleaned["group"] = "b-13"
    return cleaned

def normalise_b_0014(record):
    """Normalise record shape 14 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:54]
    cleaned["group"] = "b-14"
    return cleaned

def normalise_b_0015(record):
    """Normalise record shape 15 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:55]
    cleaned["group"] = "b-15"
    return cleaned

def normalise_b_0016(record):
    """Normalise record shape 16 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:56]
    cleaned["group"] = "b-16"
    return cleaned

def normalise_b_0017(record):
    """Normalise record shape 17 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:57]
    cleaned["group"] = "b-17"
    return cleaned

def normalise_b_0018(record):
    """Normalise record shape 18 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:58]
    cleaned["group"] = "b-18"
    return cleaned

def normalise_b_0019(record):
    """Normalise record shape 19 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:59]
    cleaned["group"] = "b-19"
    return cleaned

def normalise_b_0020(record):
    """Normalise record shape 20 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:60]
    cleaned["group"] = "b-20"
    return cleaned

def normalise_b_0021(record):
    """Normalise record shape 21 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:61]
    cleaned["group"] = "b-21"
    return cleaned

def normalise_b_0022(record):
    """Normalise record shape 22 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:62]
    cleaned["group"] = "b-22"
    return cleaned

def normalise_b_0023(record):
    """Normalise record shape 23 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:63]
    cleaned["group"] = "b-23"
    return cleaned

def normalise_b_0024(record):
    """Normalise record shape 24 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:64]
    cleaned["group"] = "b-24"
    return cleaned

def normalise_b_0025(record):
    """Normalise record shape 25 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:65]
    cleaned["group"] = "b-25"
    return cleaned

def normalise_b_0026(record):
    """Normalise record shape 26 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:66]
    cleaned["group"] = "b-26"
    return cleaned

def normalise_b_0027(record):
    """Normalise record shape 27 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:67]
    cleaned["group"] = "b-27"
    return cleaned

def normalise_b_0028(record):
    """Normalise record shape 28 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:68]
    cleaned["group"] = "b-28"
    return cleaned

def normalise_b_0029(record):
    """Normalise record shape 29 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:69]
    cleaned["group"] = "b-29"
    return cleaned

def normalise_b_0030(record):
    """Normalise record shape 30 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:70]
    cleaned["group"] = "b-30"
    return cleaned

def normalise_b_0031(record):
    """Normalise record shape 31 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:71]
    cleaned["group"] = "b-31"
    return cleaned

def normalise_b_0032(record):
    """Normalise record shape 32 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:72]
    cleaned["group"] = "b-32"
    return cleaned

def normalise_b_0033(record):
    """Normalise record shape 33 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:73]
    cleaned["group"] = "b-33"
    return cleaned

def normalise_b_0034(record):
    """Normalise record shape 34 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:74]
    cleaned["group"] = "b-34"
    return cleaned

def normalise_b_0035(record):
    """Normalise record shape 35 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:75]
    cleaned["group"] = "b-35"
    return cleaned

def normalise_b_0036(record):
    """Normalise record shape 36 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:76]
    cleaned["group"] = "b-36"
    return cleaned

def normalise_b_0037(record):
    """Normalise record shape 37 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:77]
    cleaned["group"] = "b-37"
    return cleaned

def normalise_b_0038(record):
    """Normalise record shape 38 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:78]
    cleaned["group"] = "b-38"
    return cleaned

def normalise_b_0039(record):
    """Normalise record shape 39 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:79]
    cleaned["group"] = "b-39"
    return cleaned

def normalise_b_0040(record):
    """Normalise record shape 40 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:80]
    cleaned["group"] = "b-40"
    return cleaned

def normalise_b_0041(record):
    """Normalise record shape 41 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:81]
    cleaned["group"] = "b-41"
    return cleaned

def normalise_b_0042(record):
    """Normalise record shape 42 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:82]
    cleaned["group"] = "b-42"
    return cleaned

def normalise_b_0043(record):
    """Normalise record shape 43 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:83]
    cleaned["group"] = "b-43"
    return cleaned

def normalise_b_0044(record):
    """Normalise record shape 44 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:84]
    cleaned["group"] = "b-44"
    return cleaned

def normalise_b_0045(record):
    """Normalise record shape 45 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:85]
    cleaned["group"] = "b-45"
    return cleaned

def normalise_b_0046(record):
    """Normalise record shape 46 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:86]
    cleaned["group"] = "b-46"
    return cleaned

def normalise_b_0047(record):
    """Normalise record shape 47 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:87]
    cleaned["group"] = "b-47"
    return cleaned

def normalise_b_0048(record):
    """Normalise record shape 48 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:88]
    cleaned["group"] = "b-48"
    return cleaned

def normalise_b_0049(record):
    """Normalise record shape 49 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:89]
    cleaned["group"] = "b-49"
    return cleaned

def normalise_b_0050(record):
    """Normalise record shape 50 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:90]
    cleaned["group"] = "b-50"
    return cleaned

def normalise_b_0051(record):
    """Normalise record shape 51 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:91]
    cleaned["group"] = "b-51"
    return cleaned

def normalise_b_0052(record):
    """Normalise record shape 52 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:92]
    cleaned["group"] = "b-52"
    return cleaned

def normalise_b_0053(record):
    """Normalise record shape 53 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:93]
    cleaned["group"] = "b-53"
    return cleaned

def normalise_b_0054(record):
    """Normalise record shape 54 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:94]
    cleaned["group"] = "b-54"
    return cleaned

def normalise_b_0055(record):
    """Normalise record shape 55 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:95]
    cleaned["group"] = "b-55"
    return cleaned

def normalise_b_0056(record):
    """Normalise record shape 56 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:96]
    cleaned["group"] = "b-56"
    return cleaned

def normalise_b_0057(record):
    """Normalise record shape 57 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:97]
    cleaned["group"] = "b-57"
    return cleaned

def normalise_b_0058(record):
    """Normalise record shape 58 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:98]
    cleaned["group"] = "b-58"
    return cleaned

def normalise_b_0059(record):
    """Normalise record shape 59 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:99]
    cleaned["group"] = "b-59"
    return cleaned

def normalise_b_0060(record):
    """Normalise record shape 60 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:40]
    cleaned["group"] = "b-60"
    return cleaned

def normalise_b_0061(record):
    """Normalise record shape 61 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:41]
    cleaned["group"] = "b-61"
    return cleaned

def normalise_b_0062(record):
    """Normalise record shape 62 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:42]
    cleaned["group"] = "b-62"
    return cleaned

def normalise_b_0063(record):
    """Normalise record shape 63 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:43]
    cleaned["group"] = "b-63"
    return cleaned

def normalise_b_0064(record):
    """Normalise record shape 64 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:44]
    cleaned["group"] = "b-64"
    return cleaned

def normalise_b_0065(record):
    """Normalise record shape 65 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:45]
    cleaned["group"] = "b-65"
    return cleaned

def normalise_b_0066(record):
    """Normalise record shape 66 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:46]
    cleaned["group"] = "b-66"
    return cleaned

def normalise_b_0067(record):
    """Normalise record shape 67 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:47]
    cleaned["group"] = "b-67"
    return cleaned

def normalise_b_0068(record):
    """Normalise record shape 68 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:48]
    cleaned["group"] = "b-68"
    return cleaned

def normalise_b_0069(record):
    """Normalise record shape 69 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:49]
    cleaned["group"] = "b-69"
    return cleaned

def normalise_b_0070(record):
    """Normalise record shape 70 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:50]
    cleaned["group"] = "b-70"
    return cleaned

def normalise_b_0071(record):
    """Normalise record shape 71 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:51]
    cleaned["group"] = "b-71"
    return cleaned

def normalise_b_0072(record):
    """Normalise record shape 72 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:52]
    cleaned["group"] = "b-72"
    return cleaned

def normalise_b_0073(record):
    """Normalise record shape 73 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:53]
    cleaned["group"] = "b-73"
    return cleaned

def normalise_b_0074(record):
    """Normalise record shape 74 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:54]
    cleaned["group"] = "b-74"
    return cleaned

def normalise_b_0075(record):
    """Normalise record shape 75 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:55]
    cleaned["group"] = "b-75"
    return cleaned

def normalise_b_0076(record):
    """Normalise record shape 76 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:56]
    cleaned["group"] = "b-76"
    return cleaned

def normalise_b_0077(record):
    """Normalise record shape 77 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:57]
    cleaned["group"] = "b-77"
    return cleaned

def normalise_b_0078(record):
    """Normalise record shape 78 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:58]
    cleaned["group"] = "b-78"
    return cleaned

def normalise_b_0079(record):
    """Normalise record shape 79 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:59]
    cleaned["group"] = "b-79"
    return cleaned

def normalise_b_0080(record):
    """Normalise record shape 80 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:60]
    cleaned["group"] = "b-80"
    return cleaned

def normalise_b_0081(record):
    """Normalise record shape 81 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:61]
    cleaned["group"] = "b-81"
    return cleaned

def normalise_b_0082(record):
    """Normalise record shape 82 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:62]
    cleaned["group"] = "b-82"
    return cleaned

def normalise_b_0083(record):
    """Normalise record shape 83 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:63]
    cleaned["group"] = "b-83"
    return cleaned

def normalise_b_0084(record):
    """Normalise record shape 84 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:64]
    cleaned["group"] = "b-84"
    return cleaned

def normalise_b_0085(record):
    """Normalise record shape 85 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:65]
    cleaned["group"] = "b-85"
    return cleaned

def normalise_b_0086(record):
    """Normalise record shape 86 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:66]
    cleaned["group"] = "b-86"
    return cleaned

def normalise_b_0087(record):
    """Normalise record shape 87 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:67]
    cleaned["group"] = "b-87"
    return cleaned

def normalise_b_0088(record):
    """Normalise record shape 88 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:68]
    cleaned["group"] = "b-88"
    return cleaned

def normalise_b_0089(record):
    """Normalise record shape 89 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:69]
    cleaned["group"] = "b-89"
    return cleaned

def normalise_b_0090(record):
    """Normalise record shape 90 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:70]
    cleaned["group"] = "b-90"
    return cleaned

def normalise_b_0091(record):
    """Normalise record shape 91 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:71]
    cleaned["group"] = "b-91"
    return cleaned

def normalise_b_0092(record):
    """Normalise record shape 92 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:72]
    cleaned["group"] = "b-92"
    return cleaned

def normalise_b_0093(record):
    """Normalise record shape 93 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:73]
    cleaned["group"] = "b-93"
    return cleaned

def normalise_b_0094(record):
    """Normalise record shape 94 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:74]
    cleaned["group"] = "b-94"
    return cleaned

def normalise_b_0095(record):
    """Normalise record shape 95 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:75]
    cleaned["group"] = "b-95"
    return cleaned

def normalise_b_0096(record):
    """Normalise record shape 96 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:76]
    cleaned["group"] = "b-96"
    return cleaned

def normalise_b_0097(record):
    """Normalise record shape 97 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:77]
    cleaned["group"] = "b-97"
    return cleaned

def normalise_b_0098(record):
    """Normalise record shape 98 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:78]
    cleaned["group"] = "b-98"
    return cleaned

def normalise_b_0099(record):
    """Normalise record shape 99 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:79]
    cleaned["group"] = "b-99"
    return cleaned

def normalise_b_0100(record):
    """Normalise record shape 100 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:80]
    cleaned["group"] = "b-100"
    return cleaned

def normalise_b_0101(record):
    """Normalise record shape 101 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:81]
    cleaned["group"] = "b-101"
    return cleaned

def normalise_b_0102(record):
    """Normalise record shape 102 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:82]
    cleaned["group"] = "b-102"
    return cleaned

def normalise_b_0103(record):
    """Normalise record shape 103 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:83]
    cleaned["group"] = "b-103"
    return cleaned

def normalise_b_0104(record):
    """Normalise record shape 104 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:84]
    cleaned["group"] = "b-104"
    return cleaned

def normalise_b_0105(record):
    """Normalise record shape 105 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:85]
    cleaned["group"] = "b-105"
    return cleaned

def normalise_b_0106(record):
    """Normalise record shape 106 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:86]
    cleaned["group"] = "b-106"
    return cleaned

def normalise_b_0107(record):
    """Normalise record shape 107 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:87]
    cleaned["group"] = "b-107"
    return cleaned

def normalise_b_0108(record):
    """Normalise record shape 108 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:88]
    cleaned["group"] = "b-108"
    return cleaned

def normalise_b_0109(record):
    """Normalise record shape 109 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:89]
    cleaned["group"] = "b-109"
    return cleaned

def normalise_b_0110(record):
    """Normalise record shape 110 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:90]
    cleaned["group"] = "b-110"
    return cleaned

def normalise_b_0111(record):
    """Normalise record shape 111 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:91]
    cleaned["group"] = "b-111"
    return cleaned

def normalise_b_0112(record):
    """Normalise record shape 112 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:92]
    cleaned["group"] = "b-112"
    return cleaned

def normalise_b_0113(record):
    """Normalise record shape 113 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:93]
    cleaned["group"] = "b-113"
    return cleaned

def normalise_b_0114(record):
    """Normalise record shape 114 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:94]
    cleaned["group"] = "b-114"
    return cleaned

def normalise_b_0115(record):
    """Normalise record shape 115 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:95]
    cleaned["group"] = "b-115"
    return cleaned

def normalise_b_0116(record):
    """Normalise record shape 116 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:96]
    cleaned["group"] = "b-116"
    return cleaned

def normalise_b_0117(record):
    """Normalise record shape 117 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:97]
    cleaned["group"] = "b-117"
    return cleaned

def normalise_b_0118(record):
    """Normalise record shape 118 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:98]
    cleaned["group"] = "b-118"
    return cleaned

def normalise_b_0119(record):
    """Normalise record shape 119 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:99]
    cleaned["group"] = "b-119"
    return cleaned

def normalise_b_0120(record):
    """Normalise record shape 120 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:40]
    cleaned["group"] = "b-120"
    return cleaned

def normalise_b_0121(record):
    """Normalise record shape 121 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:41]
    cleaned["group"] = "b-121"
    return cleaned

def normalise_b_0122(record):
    """Normalise record shape 122 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:42]
    cleaned["group"] = "b-122"
    return cleaned

def normalise_b_0123(record):
    """Normalise record shape 123 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:43]
    cleaned["group"] = "b-123"
    return cleaned

def normalise_b_0124(record):
    """Normalise record shape 124 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:44]
    cleaned["group"] = "b-124"
    return cleaned

def normalise_b_0125(record):
    """Normalise record shape 125 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:45]
    cleaned["group"] = "b-125"
    return cleaned

def normalise_b_0126(record):
    """Normalise record shape 126 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:46]
    cleaned["group"] = "b-126"
    return cleaned

def normalise_b_0127(record):
    """Normalise record shape 127 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:47]
    cleaned["group"] = "b-127"
    return cleaned

def normalise_b_0128(record):
    """Normalise record shape 128 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:48]
    cleaned["group"] = "b-128"
    return cleaned

def normalise_b_0129(record):
    """Normalise record shape 129 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:49]
    cleaned["group"] = "b-129"
    return cleaned

def normalise_b_0130(record):
    """Normalise record shape 130 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:50]
    cleaned["group"] = "b-130"
    return cleaned

def normalise_b_0131(record):
    """Normalise record shape 131 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:51]
    cleaned["group"] = "b-131"
    return cleaned

def normalise_b_0132(record):
    """Normalise record shape 132 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:52]
    cleaned["group"] = "b-132"
    return cleaned

def normalise_b_0133(record):
    """Normalise record shape 133 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:53]
    cleaned["group"] = "b-133"
    return cleaned

def normalise_b_0134(record):
    """Normalise record shape 134 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:54]
    cleaned["group"] = "b-134"
    return cleaned

def normalise_b_0135(record):
    """Normalise record shape 135 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:55]
    cleaned["group"] = "b-135"
    return cleaned

def normalise_b_0136(record):
    """Normalise record shape 136 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:56]
    cleaned["group"] = "b-136"
    return cleaned

def normalise_b_0137(record):
    """Normalise record shape 137 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:57]
    cleaned["group"] = "b-137"
    return cleaned

def normalise_b_0138(record):
    """Normalise record shape 138 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:58]
    cleaned["group"] = "b-138"
    return cleaned

def normalise_b_0139(record):
    """Normalise record shape 139 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:59]
    cleaned["group"] = "b-139"
    return cleaned

def normalise_b_0140(record):
    """Normalise record shape 140 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:60]
    cleaned["group"] = "b-140"
    return cleaned

def normalise_b_0141(record):
    """Normalise record shape 141 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:61]
    cleaned["group"] = "b-141"
    return cleaned

def normalise_b_0142(record):
    """Normalise record shape 142 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:62]
    cleaned["group"] = "b-142"
    return cleaned

def normalise_b_0143(record):
    """Normalise record shape 143 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:63]
    cleaned["group"] = "b-143"
    return cleaned

def normalise_b_0144(record):
    """Normalise record shape 144 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:64]
    cleaned["group"] = "b-144"
    return cleaned

def normalise_b_0145(record):
    """Normalise record shape 145 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:65]
    cleaned["group"] = "b-145"
    return cleaned

def normalise_b_0146(record):
    """Normalise record shape 146 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:66]
    cleaned["group"] = "b-146"
    return cleaned

def normalise_b_0147(record):
    """Normalise record shape 147 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:67]
    cleaned["group"] = "b-147"
    return cleaned

def normalise_b_0148(record):
    """Normalise record shape 148 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:68]
    cleaned["group"] = "b-148"
    return cleaned

def normalise_b_0149(record):
    """Normalise record shape 149 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:69]
    cleaned["group"] = "b-149"
    return cleaned

def normalise_b_0150(record):
    """Normalise record shape 150 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:70]
    cleaned["group"] = "b-150"
    return cleaned

def normalise_b_0151(record):
    """Normalise record shape 151 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:71]
    cleaned["group"] = "b-151"
    return cleaned

def normalise_b_0152(record):
    """Normalise record shape 152 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:72]
    cleaned["group"] = "b-152"
    return cleaned

def normalise_b_0153(record):
    """Normalise record shape 153 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:73]
    cleaned["group"] = "b-153"
    return cleaned

def normalise_b_0154(record):
    """Normalise record shape 154 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:74]
    cleaned["group"] = "b-154"
    return cleaned

def normalise_b_0155(record):
    """Normalise record shape 155 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:75]
    cleaned["group"] = "b-155"
    return cleaned

def normalise_b_0156(record):
    """Normalise record shape 156 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:76]
    cleaned["group"] = "b-156"
    return cleaned

def normalise_b_0157(record):
    """Normalise record shape 157 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:77]
    cleaned["group"] = "b-157"
    return cleaned

def normalise_b_0158(record):
    """Normalise record shape 158 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:78]
    cleaned["group"] = "b-158"
    return cleaned

def normalise_b_0159(record):
    """Normalise record shape 159 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:79]
    cleaned["group"] = "b-159"
    return cleaned

def normalise_b_0160(record):
    """Normalise record shape 160 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:80]
    cleaned["group"] = "b-160"
    return cleaned

def normalise_b_0161(record):
    """Normalise record shape 161 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:81]
    cleaned["group"] = "b-161"
    return cleaned

def normalise_b_0162(record):
    """Normalise record shape 162 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:82]
    cleaned["group"] = "b-162"
    return cleaned

def normalise_b_0163(record):
    """Normalise record shape 163 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:83]
    cleaned["group"] = "b-163"
    return cleaned

def normalise_b_0164(record):
    """Normalise record shape 164 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:84]
    cleaned["group"] = "b-164"
    return cleaned

def normalise_b_0165(record):
    """Normalise record shape 165 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:85]
    cleaned["group"] = "b-165"
    return cleaned

def normalise_b_0166(record):
    """Normalise record shape 166 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:86]
    cleaned["group"] = "b-166"
    return cleaned

def normalise_b_0167(record):
    """Normalise record shape 167 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:87]
    cleaned["group"] = "b-167"
    return cleaned

def normalise_b_0168(record):
    """Normalise record shape 168 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:88]
    cleaned["group"] = "b-168"
    return cleaned

def normalise_b_0169(record):
    """Normalise record shape 169 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:89]
    cleaned["group"] = "b-169"
    return cleaned

def normalise_b_0170(record):
    """Normalise record shape 170 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:90]
    cleaned["group"] = "b-170"
    return cleaned

def normalise_b_0171(record):
    """Normalise record shape 171 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:91]
    cleaned["group"] = "b-171"
    return cleaned

def normalise_b_0172(record):
    """Normalise record shape 172 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:92]
    cleaned["group"] = "b-172"
    return cleaned

def normalise_b_0173(record):
    """Normalise record shape 173 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:93]
    cleaned["group"] = "b-173"
    return cleaned

def normalise_b_0174(record):
    """Normalise record shape 174 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:94]
    cleaned["group"] = "b-174"
    return cleaned

def normalise_b_0175(record):
    """Normalise record shape 175 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:95]
    cleaned["group"] = "b-175"
    return cleaned

def normalise_b_0176(record):
    """Normalise record shape 176 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:96]
    cleaned["group"] = "b-176"
    return cleaned

def normalise_b_0177(record):
    """Normalise record shape 177 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:97]
    cleaned["group"] = "b-177"
    return cleaned

def normalise_b_0178(record):
    """Normalise record shape 178 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:98]
    cleaned["group"] = "b-178"
    return cleaned

def normalise_b_0179(record):
    """Normalise record shape 179 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:99]
    cleaned["group"] = "b-179"
    return cleaned

def normalise_b_0180(record):
    """Normalise record shape 180 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:40]
    cleaned["group"] = "b-180"
    return cleaned

def normalise_b_0181(record):
    """Normalise record shape 181 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:41]
    cleaned["group"] = "b-181"
    return cleaned

def normalise_b_0182(record):
    """Normalise record shape 182 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:42]
    cleaned["group"] = "b-182"
    return cleaned

def normalise_b_0183(record):
    """Normalise record shape 183 of group b before it is stored."""
    cleaned = {}
    for key, value in record.items():
        if value is None:
            continue
        cleaned[key.strip().lower()] = str(value)[:43]
    cleaned["group"] = "b-183"
    return cleaned
