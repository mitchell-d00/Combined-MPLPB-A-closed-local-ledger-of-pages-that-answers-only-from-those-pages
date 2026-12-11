"""Combined MPLPB: a closed local ledger of pages that answers only from those pages.

Return, ambiguous, or not in corpus. Never blend. Standard library only.
"""

__version__ = "1.0.0"

# Versioned runtime support, not a modification or exception to frozen seals.
from .compat import install_path_compatibility as _install_path_compatibility
_install_path_compatibility()
