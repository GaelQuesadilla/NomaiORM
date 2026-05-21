from nomaiorm.Fields.Field import (
    Field, CharField, VarCharField, TextField,
    SmallIntField, IntegerField, BigIntegerField,
    DateField, TimeField, BooleanField, IdField, HashField
)
from nomaiorm.Model.Model import Model
from typing import List
from nomaiorm.Exceptions import NotImplemented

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

    def get_create_table_query(model: Model) -> str:
        raise NotImplemented()

    def get_insert_table_query(model: Model, **kwargs) -> str:
        raise NotImplemented()

    def get_select_table_query(model: Model, **kwargs) -> str:
        raise NotImplemented()

    def get_update_query(model: Model, **kwargs) -> str:
        raise NotImplemented()

    def get_delete_query(model: Model, **kwargs) -> str:
        raise NotImplemented()

    def get_version_query() -> str:
        raise NotImplemented()
