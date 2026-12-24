"""Obserwator operation manifest: 18 operations in four categories (ADR-001, ADR-004).

``obserwator_catalog``, ``obserwator_current`` and ``obserwator_series`` are in
``ops_data`` and ``obserwator_archives`` in ``ops_archives``. Every operation is a
call builder over the tool's command catalog, run by the client of ``client.py``.
PMAXTP is not offered (ADR-035).
"""

from retman.registry.manifest import ManifestSpec
from retman.tools.obserwator.ops_archives import OPERATIONS as ARCHIVE_OPERATIONS
from retman.tools.obserwator.ops_data import OPERATIONS as DATA_OPERATIONS

MANIFEST: ManifestSpec = {
    "tool": "obserwator",
    "distribution": "obserwator",
    # The series are Parquet files: the [store] extra brings pyarrow
    "source": "obserwator[store] @ git+https://github.com/Daldek/Obserwator@3816b3c6a4d769a62335c63f2c6d02ae5af60b8b",
    # Only what the pin gives: later 3.x versions renamed the providers (ADR-035)
    "supported_versions": ">=3.0.0.dev0,<3.1",
    "translations": {"pl": "pl.toml", "en": "en.toml"},
    "client": "retman.tools.obserwator.client:create_client",
    "operations": [*DATA_OPERATIONS, *ARCHIVE_OPERATIONS],
}
