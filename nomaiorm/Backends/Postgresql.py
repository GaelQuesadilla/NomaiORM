from nomaiorm.Fields.Field import (
    Field, CharField, VarCharField, TextField,
    SmallIntField, IntegerField, BigIntegerField,
    DateField, TimeField, BooleanField, IdField, HashField
)
from nomaiorm.Model.Model import Model
from typing import List

from nomaiorm.Backends.AbstractBackend import AbstractBackend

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


class PostgreSQL(AbstractBackend):

    def _get_create_table_query(self, model: Model) -> str:
        columns = []

        for name, field in model._fields.items():
            resolver = TYPE_MAP.get(type(field), None)
            if resolver is None:
                raise NotImplementedError(
                    f"No SQL type defined for {type(field).__name__}")

            sql_type = resolver(field)
            constraints: List[str] = []

            if field.nullable:
                constraints.append("NULL")
            else:
                constraints.append("NOT NULL")

            if field.primary_key:
                constraints.append("PRIMARY KEY")

            if isinstance(field, IdField):
                constraints.clear()

            columns.append(f"{name} {sql_type} {' '.join(constraints)}")

        return f"CREATE TABLE IF NOT EXISTS {model._tableName} ({', '.join(columns)})"
