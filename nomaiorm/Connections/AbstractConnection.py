
from nomaiorm.Model.Model import Model
from typing import List
from nomaiorm.Exceptions import NotImplemented
from nomaiorm.QuerySet.QuerySet import QuerySet


class AbstractBackend:

    def create_table(model: Model) -> None:
        raise NotImplemented()

    def insert_table() -> None:
        raise NotImplemented()

    def select_table(model: Model, **kwargs) -> QuerySet:
        raise NotImplemented()

    def update(model: Model, **kwargs) -> None:
        raise NotImplemented()

    def delete(model: Model, **kwargs) -> None:
        raise NotImplemented()
