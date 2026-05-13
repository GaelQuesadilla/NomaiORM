import pytest

from test.test_models import CharModel, VarCharModel, UserModel


from nomaiorm.Backends.Postgresql import PostgreSQL


class TestCreateTable:

    @pytest.fixture
    def postgresql(self):
        return PostgreSQL()

    def test_CHAR_postgresql(self, postgresql):

        SQL = postgresql._get_create_table_query(CharModel)

        print(SQL)

        expectedSQL = "CREATE TABLE IF NOT EXISTS charmodel (charfield CHAR(10) NOT NULL)"
        assert SQL == expectedSQL

    def test_VARCHAR_postgresql(self, postgresql):

        SQL = postgresql._get_create_table_query(VarCharModel)

        print(SQL)

        expectedSQL = "CREATE TABLE IF NOT EXISTS varcharmodel (varcharfield VARCHAR(15) NOT NULL)"
        assert SQL == expectedSQL

    def test_USER_postgresql(self, postgresql):

        SQL = postgresql._get_create_table_query(UserModel)
        print(UserModel.id.primary_key)
        print(SQL)

        expectedSQL = "CREATE TABLE IF NOT EXISTS usermodel (id SERIAL , name VARCHAR(50) NOT NULL, email VARCHAR(50) NOT NULL, password VARCHAR(100) NOT NULL)"
        assert SQL == expectedSQL
