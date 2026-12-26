from flask_sqlalchemy.extension import _FSAModel
from flask_sqlalchemy import SQLAlchemy
from typing import Any, Type

class CRUD:
    def __init__(self, db: SQLAlchemy, model: Type[_FSAModel]) -> None:
        self._db = db
        self._model = model

    #=====================CREATE=====================

    def create(self, **data: Any) -> _FSAModel:
        """Create a new record in the database."""
        record = self._model(**data)

        try:
            self._db.session.add(record)
            self._db.session.commit()
        except Exception:
            self._db.session.rollback()
            raise

        return record

    #=====================READ=====================

    def read(self, id: int) -> _FSAModel | None:
        """Read a record from the database by its ID."""
        return self._db.session.get(self._model, id)

    #=====================UPDATE=====================

    def update(self, id: int, **data: Any) -> _FSAModel | None:
        """Update a record in the database by its ID."""
        record = self.read(id)

        if record is None:
            return None

        for key, value in data.items():
            setattr(record, key, value)

        try:
            self._db.session.commit()
        except Exception:
            self._db.session.rollback()
            raise

        return record

    #=====================DELETE=====================

    def delete(self, id: int) -> _FSAModel | None:
        """Delete a record from the database by its ID."""
        record = self.read(id)

        if record is None:
            return None

        try:
            self._db.session.delete(record)
            self._db.session.commit()
        except Exception:
            self._db.session.rollback()
            raise

        return record