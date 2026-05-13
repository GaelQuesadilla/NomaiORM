class ORMException(Exception):
    """Base exception for the ORM"""


class NotImplemented(ORMException):
    """Method or class not implemented"""


class ValidationError(ORMException):
    """Raised when a field value fails validation"""
