
from nomaiorm.Model.Model import Model
from typing import List, Optional
from nomaiorm.Exceptions import NotImplemented
from nomaiorm.QuerySet.QuerySet import QuerySet
import psycopg2


class AbstractConnection:
    _connection: psycopg2._T_conn

    def connect(self, host: str, database: str, user: str, password: str):
        raise NotImplemented()

    def _execute(self, query):
        cursor = self._connection.cursor()
        cursor.execute(query)
        cursor.close()

    def _execute_and_fetch_one(self, query) -> QuerySet:
        cursor = self._connection.cursor()
        cursor.execute(query)
        result = cursor.fetchone()
        cursor.close

        return QuerySet(results=[result])

    def _execute_and_fetch_all(self, query) -> QuerySet:
        cursor = self._connection.cursor()
        cursor.execute(query)
        results = cursor.fetchall()
        cursor.close

        return QuerySet(results=results)

    def version(self):
        raise NotImplemented()

    def create_table(self, model: Model) -> None:
        raise NotImplemented()

    def insert_table(self) -> None:
        raise NotImplemented()

    def select_table(self, model: Model, **kwargs) -> QuerySet:
        raise NotImplemented()

    def update(self, model: Model, **kwargs) -> None:
        raise NotImplemented()

    def delete(self, model: Model, **kwargs) -> None:
        raise NotImplemented()
