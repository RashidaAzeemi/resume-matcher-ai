
import json
import re
from pathlib import Path


# Locate taxonomy.json from the project root
PROJECT_ROOT = Path(__file__).resolve().parents[3]
TAXONOMY_PATH = PROJECT_ROOT / "data" / "taxonomy.json"


def load_taxonomy():
    """Load canonical skills and their aliases."""
    with open(TAXONOMY_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def extract_skills(text: str) -> dict:
    """
    Extract skills from text and normalize them.

    Returns:
        {
            "canonical_skills": [...],
            "raw_matched_aliases": [...]
        }
    """
    if not isinstance(text, str) or not text.strip():
        return {
            "canonical_skills": [],
            "raw_matched_aliases": []
        }

    taxonomy = load_taxonomy()

    canonical_skills = set()
    raw_matched_aliases = set()

    for canonical, aliases in taxonomy.items():
        for alias in aliases:
            pattern = (
                r"(?<![A-Za-z0-9_+#.])"
                + re.escape(alias)
                + r"(?![A-Za-z0-9_+#.])"
            )

            matches = re.finditer(pattern, text, flags=re.IGNORECASE)

            for match in matches:
                canonical_skills.add(canonical)
                raw_matched_aliases.add(match.group(0))

    return {
        "canonical_skills": sorted(canonical_skills),
        "raw_matched_aliases": sorted(raw_matched_aliases, key=str.lower)
    }
