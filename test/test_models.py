from nomaiorm.Model.Model import Model
from nomaiorm.Fields import Field, CharField, VarCharField, IntegerField, IdField, HashField


class CharModel(Model):
    charfield = CharField(nullable=False, primary_key=False, length=10)


class VarCharModel(Model):
    varcharfield = VarCharField(
        nullable=False, primary_key=False, max_length=15)


class UserModel(Model):
    id = IdField()
    name = VarCharField(nullable=False, max_length=50)
    email = VarCharField(nullable=False, max_length=50)
    password = HashField()
