"""
Base module for API examples, mirroring the Aspose.Words DocsExamples structure.

The examples read their input documents from tests/data/input/ and write their
output to ApiExamples/output/.
"""

import os
from pathlib import Path

_PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Input documents
MY_DIR = str(_PROJECT_ROOT / "tests" / "data" / "input") + os.sep

# Output files
ARTIFACTS_DIR = str(_PROJECT_ROOT / "ApiExamples" / "output") + os.sep

os.makedirs(ARTIFACTS_DIR, exist_ok=True)


def output_text(path):
    """The text of a saved .pdf, .md or .txt file (PDF text is read with pdfplumber)."""
    if str(path).endswith(".pdf"):
        import pdfplumber  # from the dev extra: pip install aspose-words-foss[dev]

        with pdfplumber.open(path) as pdf:
            return "\n".join(page.extract_text() for page in pdf.pages)
    return Path(path).read_text(encoding="utf-8-sig")


class DocsExamplesBase:
    """Base class for API examples, mirroring Aspose.Words DocsExamples."""

    @classmethod
    def run_all(cls):
        """Run every example of the class in order: ``python ApiExamples/<file>.py``."""
        print(f"=== {cls.__name__} ===")
        examples = cls()
        for name in vars(cls):
            if name.startswith("test_"):
                getattr(examples, name)()
                print(f"  {name[len('test_'):]}: done")
        print(f"\nOutput files are in: {ARTIFACTS_DIR}")
