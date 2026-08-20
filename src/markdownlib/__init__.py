"""MarkdownLib: A small markdown-to-HTML converter with code blocks and tables."""

__version__ = "1.0.0"

from .core import run
from .cli import main

__all__ = ["main", "run", "__version__"]