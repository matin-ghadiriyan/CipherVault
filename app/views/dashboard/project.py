from flask import Blueprint, request, render_template, redirect, url_for, flash, abort
from flask_login import current_user, login_required
from werkzeug.wrappers.response import Response as R
from ...database import Project as P
from ...extensions import project
from typing import Dict, TypeVar
from ...i18n import t

bp = Blueprint("bp", __name__, url_prefix="/project")

T_Project = TypeVar("T_Project", bound=P)

@bp.route("/", methods=["GET"])
@login_required
def project_list():
    projects = project.get_project_list(owner_id=current_user.id)
    return render_template("dashboard/project/list.html", projects=projects)

@bp.route("/create", methods=["GET", "POST"])
@login_required
def project_create() -> R | str:
    values: Dict[str, str] = {"name": "", "description": ""}
    if request.method == "POST":
        values = project._form_values()
        if project._validate_project(values):
            project.create_project(
                name=values["name"],
                description=values["description"] or None,
                owner_id=current_user.id,
            )
            flash(t("flash.project_created"), "success")
            return redirect(url_for("bp.project_list"))
        return render_template("dashboard/project/create.html", values=values)
    return render_template("dashboard/project/create.html", values=values)

@bp.route("/<int:project_id>", methods=["GET"])
@login_required
def project_detail(project_id: int) -> str:
    item = project.get_project(project_id, owner_id=current_user.id)
    if item is None:
        abort(404)
    return render_template("dashboard/project/detail.html", project=item)

@bp.route("/<int:project_id>/delete", methods=["POST"])
@login_required
def project_delete(project_id: int) -> R:
    item = project.get_project(project_id, owner_id=current_user.id)
    if item is None:
        abort(404)
    project.delete_project(project_id)
    flash(t("flash.project_deleted"), "success")
    return redirect(url_for("bp.project_list"))

@bp.route("/<int:project_id>/update", methods=["POST", "GET"])
@login_required
def project_update(project_id: int) -> R | str:
    item: P | None = project.get_project(
        project_id,
        owner_id=current_user.id
    )

    if item is None:
        abort(404)

    values: Dict[str, str] = {
        "name": item.name,
        "description": item.description or ""
    }

    if request.method == "POST":
        values = project._form_values()

        if project._validate_project(values):
            project.update_project(
                project_id,
                name=values["name"],
                description=values["description"] or None,
            )

            flash(t("flash.project_updated"), "success")

            return redirect(
                url_for("bp.project_detail", project_id=project_id)
            )

    return render_template(
        "dashboard/project/update.html",
        project=item,
        values=values
    )