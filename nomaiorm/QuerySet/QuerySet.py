
from __future__ import annotations
from typing import Tuple, Any, Optional, Union
from nomaiorm.Model.Model import Model
from datetime import date


class QuerySet:
    def __init__(
        self,
        model: Model,
        backend: Any,
        filters: Optional[Tuple[str]] = None,
        order_by: Optional[Tuple[str]] = None,
        limit: Optional[int] = None
    ):
        self._model = model
        self._backend = backend
        self._filters = filters
        self._order_by = order_by
        self._limit = limit

        self._results: Optional[
            Tuple[Union[str, int, float, date, bool]]
        ] = None
