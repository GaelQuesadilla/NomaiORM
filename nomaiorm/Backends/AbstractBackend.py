from nomaiorm.Fields import (
    Field, CharField, VarCharField, TextField,
    SmallIntField, IntegerField, BigIntegerField,
    DateField, TimeField, BooleanField, IdField, HashField
)
from nomaiorm.Model.Model import Model
from typing import List
from nomaiorm.Exceptions import NotImplemented
from nomaiorm.QuerySet.QuerySet import QuerySet

TYPE_MAP = {
    CharField: lambda f: f"CHAR({f.length})",
    VarCharField: lambda f: f"VARCHAR({f.max_length})",
    TextField: lambda f: "TEXT",
    SmallIntField: lambda f: "SMALLINT",
    IntegerField: lambda f: "INTEGER",
    BigIntegerField: lambda f: "BIGINT",
    DateField: lambda f: "DATE",
    TimeField: lambda f: "TIME",
    BooleanField: lambda f: "BOOLEAN",
    IdField: lambda f: "SERIAL",
    HashField: lambda f: "VARCHAR(100)",
}


class AbstractBackend:

    def _get_create_table_query(self, model: Model) -> str:
        raise NotImplemented()

    def create_table(model: Model) -> None:
        raise NotImplemented()

    def _get_insert_table_query(self, model: Model, **kwargs) -> str:
        raise NotImplemented()

    def insert_table() -> None:
        raise NotImplemented()

    def _get_select_table_query(model: Model, **kwargs) -> str:
        raise NotImplemented()

    def select_table(model: Model, **kwargs) -> QuerySet:
        raise NotImplemented()

    def _get_update_query(model: Model, **kwargs) -> str:
        raise NotImplemented()

    def update(model: Model, **kwargs) -> None:
        raise NotImplemented()

    def _get_delete_query(model: Model, **kwargs) -> str:
        raise NotImplemented()

    def delete(model: Model, **kwargs) -> None:
        raise NotImplemented()
