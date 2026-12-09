"""Create ASCII slugs for repository examples."""

import re
import unicodedata


def slugify(title: str) -> str:
    """Lowercase a title and join its ASCII letter and digit groups."""
    normalized = unicodedata.normalize("NFKD", title)
    ascii_title = normalized.encode("ascii", errors="ignore").decode("ascii")
    return "-".join(re.findall(r"[a-z0-9]+", ascii_title.lower()))
