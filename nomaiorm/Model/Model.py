

from nomaiorm.Fields.Field import Field
from typing import Dict


class MetaModel(type):
    def __new__(mcs, name, bases, namespace):
        fields = {}

        for attr, value in namespace.items():
            if isinstance(value, Field):
                fields[attr] = value

        namespace["_fields"] = fields
        namespace["_tableName"] = name.lower()

        return super().__new__(mcs, name, bases, namespace)


class Model(metaclass=MetaModel):
    _fields: Dict[str, Field] = {}
    _tableName: str = ""
