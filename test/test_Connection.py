import pytest
from test.test_models import CharModel, VarCharModel, UserModel
from nomaiorm.Connections.PostgreSQLConnection import PostgreSQLConnection
from nomaiorm.utils.config import config
from pathlib import Path
from typing import Any, Dict


class TestConnection:

    @pytest.fixture
    def postgresql_config(self):

        p_config: Dict[str, Any] = {}
        try:
            p_config = config(
                file=Path.cwd() / "test" / "configs" / "postgresql.ini",
                section="db")

        except FileNotFoundError, AttributeError:
            p_config["host"] = "localhost"
            p_config["database"] = "test"
            p_config["user"] = "nomaitest"
            p_config["password"] = "123"
            p_config["port"] = 5432

        return p_config

    def test_PostgresSQl_Connection(self, postgresql_config):
        # In order to execute this test you must change pg_hba.conf;
        # Look for the lines handling localhost and change ident (or peer) to md5 or scram-sha-256:
        # Also, you must create a "test" db with "nomaitest" user and "123" password or provide another keys in test/configs/postgresql.ini
        try:
            connection = PostgreSQLConnection()
            connection.connect(**postgresql_config)
            version = connection.version()
            print(f"{version.results=}")

            assert len(version.results) == 1

        except Exception as e:
            print("Error in Postgresql Connection")
            print(e)
            assert False
