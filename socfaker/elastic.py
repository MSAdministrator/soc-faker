"""Entry point for generating fake Elastic data."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from .elasticecs import ElasticECS


class Elastic:
    """The main entrypoint for all things Elastic."""

    def hits(self, count: int = 10) -> dict[str, Any]:
        """Returns a provided count of generated / fake Elasticsearch query hits.  Default is 10.

        Args:
            count (int, optional): The number of Elasticsearch query hits returned in a list. Defaults to 10.

        Returns:
            list: A list of Elasticsearch query hits
        """
        from .elastichits import ElasticHits

        return ElasticHits().get(count=count)

    @property
    def document(self) -> ElasticECS:
        """A generated Elastic Common Schema documents that could be sent to Elasticsearch.

        Returns:
            ElasticECS: Returns the base class for Elastic Common Schema
        """
        from .elasticecs import ElasticECS

        return ElasticECS(windows_events=True)
