from flask_sqlalchemy.extension import _FSAModel
from flask import request, flash
from collections.abc import Sequence
from typing import Any, TypeVar, Dict
from ...database import Project, db
from ..curd import CRUD
from app.i18n import t

T_Project = TypeVar("T_Project", bound=Project)

class ProjectService(CRUD):
    def __init__(self):
        super().__init__(model=Project, db=db)
        self.PROJECT_NAME_MAX = 100
        self.PROJECT_DESCRIPTION_MAX = 500


    def get_project(self, project_id: int, owner_id: int | None = None) -> Project | None:
        record:Project | None = self.read(id=project_id)
        if record is None:
            return None
        if owner_id is not None and record.owner_id != owner_id:
            return None
        return record
    def get_project_list(self, owner_id: int | None = None) -> Sequence[Any]:
        query = self._model.query
        if owner_id is not None:
            query = query.filter_by(owner_id=owner_id)
        return query.all()
    def create_project(self, **data) -> _FSAModel: return self.create(**data)
    def update_project(self, project_id: int, **data) -> _FSAModel | None: return self.update(id=project_id, **data)
    def delete_project(self, project_id: int) -> _FSAModel | None: return self.delete(id=project_id)

    def _form_values(self) -> Dict[str, str]:
        return {
            "name": (request.form.get("name") or "").strip(),
            "description": (request.form.get("description") or "").strip(),
        }

    def _validate_project(self, values: Dict[str, str]) -> bool:
        if not values["name"]:
            flash(t("flash.project_required"), "error")
            return False
        if len(values["name"]) > self.PROJECT_NAME_MAX:
            flash(t("flash.project_too_long"), "error")
            return False
        if len(values["description"]) > self.PROJECT_DESCRIPTION_MAX:
            flash(t("flash.description_too_long"), "error")
            return False
        return True