"""Resolve paths recorded before the English directory migration without rewriting the records."""

from pathlib import PurePosixPath

# Exact components only. In particular, do not translate free text, seeds, or model IDs.
RENAMES = {
    "resmi": "preregistration",
    "araclar": "tools",
    "arac": "tool",
    "arac-sinama": "tool-evaluation",
    "doz": "dose",
    "k7_doz_kilitli": "k7_dose_locked",
    "k7_doz_tam": "k7_dose_full",
    "k7_doz_donanim": "k7_dose_hardware",
    "k9_esdeger": "k9_equivalence",
    "k13_teshis": "k13_diagnosis",
    "k13_ongoru": "k13_forecast",
    "k14_prova_kart": "k14_rehearsal_gpu",
}


def current_path(recorded: str) -> str:
    """Map a historical project-relative path. Preserve an absolute path used by a caller."""
    path = PurePosixPath(recorded)
    if path.is_absolute() or ".." in path.parts:
        return recorded
    return "/".join(RENAMES.get(part, part) for part in path.parts)
