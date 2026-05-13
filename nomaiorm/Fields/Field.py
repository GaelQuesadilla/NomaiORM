from typing import Any, Optional
from nomaiorm.Exceptions import ValidationError


class Field:

    def __init__(
        self,
        primary_key: bool = False,
        nullable: bool = True,
        default: Optional[Any] = None,
        name: Optional[str] = None
    ):

        self.primary_key: bool = primary_key
        self.nullable: bool = nullable
        self.default: Any = default
        self.name: Optional[str] = name

    def validate(self, value) -> Any:
        if value is None:
            isNullAllowed: bool = self.nullable and not self.primary_key
            if not isNullAllowed:
                raise ValidationError(f"Field {self.name} cannot be null")

            return value


class CharField(Field):

    def __init__(self, length: Optional[int], primary_key=False, nullable=True, default=None, name=None):
        super().__init__(primary_key, nullable, default, name=name)
        self.length = length


class VarCharField(Field):
    def __init__(self, max_length: Optional[int], primary_key=False, nullable=True, default=None, name=None):
        super().__init__(primary_key, nullable, default, name=name)
        self.max_length = max_length


class TextField(Field):
    def __init__(self, primary_key=False, nullable=True, default=None, name=None):
        super().__init__(primary_key, nullable, default, name=name)


class SmallIntField(Field):
    def __init__(self, primary_key=False, nullable=True, default=None, name=None):
        super().__init__(primary_key, nullable, default, name=name)


class IntegerField(Field):
    def __init__(self, primary_key=False, nullable=True, default=None, name=None):
        super().__init__(primary_key, nullable, default, name=name)


class BigIntegerField(Field):
    def __init__(self, primary_key=False, nullable=True, default=None, name=None):
        super().__init__(primary_key, nullable, default, name=name)


class DateField(Field):
    def __init__(self, primary_key=False, nullable=True, default=None, name=None):
        super().__init__(primary_key, nullable, default, name=name)


class TimeField(Field):
    def __init__(self, primary_key=False, nullable=True, default=None, name=None):
        super().__init__(primary_key, nullable, default, name=name)


class BooleanField(Field):
    def __init__(self, primary_key=False, nullable=True, default=None, name=None):
        super().__init__(primary_key, nullable, default, name=name)


class IdField(Field):
    def __init__(self, name=None):
        super().__init__(primary_key=True, nullable=False, name=name)


class HashField(Field):
    def __init__(self, primary_key=False, nullable=False, default=None, name=None):
        super().__init__(primary_key, nullable, default, name=name)
