from nomaiorm.Fields import (
    Field, CharField, VarCharField, TextField,
    SmallIntField, IntegerField, BigIntegerField,
    DateField, TimeField, BooleanField, IdField, HashField
)
from nomaiorm.Model.Model import Model
from typing import List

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
        pass
