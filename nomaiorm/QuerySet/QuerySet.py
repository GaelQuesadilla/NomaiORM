
from __future__ import annotations
from typing import Tuple, Any, Optional, Union, List
from nomaiorm.Model.Model import Model
from nomaiorm.Backends.AbstractBackend import AbstractBackend
from datetime import date


class QuerySet:
    def __init__(
        self,
        model: Optional[Model] = None,
        backend: Optional[AbstractBackend] = None,
        filters: Optional[Tuple[str]] = None,
        order_by: Optional[Tuple[str]] = None,
        limit: Optional[int] = None,
        results: Optional[List[Tuple[Any, ...]]] = []
    ):
        self._model = model
        self._backend = backend
        self._filters = filters
        self._order_by = order_by
        self._limit = limit
        self.query: str = ""
        self._results = results

    @property
    def model(self):
        return self._model

    @property
    def backend(self):
        return self._backend

    @property
    def results(self):
        return self._results
