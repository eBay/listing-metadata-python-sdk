"""REST clients package."""

from __future__ import annotations

from .catalog_client import CatalogClient
from .charity_client import CharityClient
from .metadata_client import MetadataClient
from .taxonomy_client import TaxonomyClient

__all__ = [
    "CatalogClient",
    "CharityClient",
    "MetadataClient",
    "TaxonomyClient",
]
