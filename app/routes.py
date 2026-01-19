from flask import Blueprint, render_template, request, jsonify, redirect, url_for
from flask_login import login_required, current_user
from .models import Note
from .extensions import db

main = Blueprint("main", __name__)

@main.route("/")
@login_required
def home():
    return render_template("notes.html", notes=current_user.notes)

# ---------- UI ROUTES ----------

@main.route("/notes", methods=["GET", "POST"])
@login_required
def notes():
    if request.method == "POST":
        content = request.form.get("content")
        if content:
            note = Note(content=content, owner=current_user)
            db.session.add(note)
            db.session.commit()
        return redirect(url_for("main.notes"))

    return render_template("notes.html", notes=current_user.notes)


@main.route("/notes/delete/<int:note_id>", methods=["POST"])
@login_required
def delete_note(note_id):
    note = Note.query.get_or_404(note_id)

    # Security check: user can only delete their own notes
    if note.owner != current_user:
        return "Unauthorized", 403

    db.session.delete(note)
    db.session.commit()
    return redirect(url_for("main.notes"))

# ---------- API ROUTES ----------

@main.route("/api/notes", methods=["GET"])
@login_required
def get_notes():
    return jsonify([
        {"id": note.id, "content": note.content}
        for note in current_user.notes
    ])


@main.route("/api/notes", methods=["POST"])
@login_required
def create_note_api():
    data = request.get_json()
    content = data.get("content")

    if not content:
        return jsonify({"error": "Content required"}), 400

    note = Note(content=content, owner=current_user)
    db.session.add(note)
    db.session.commit()

    return jsonify({"message": "Note created", "id": note.id}), 201


@main.route("/api/notes/<int:note_id>", methods=["DELETE"])
@login_required
def delete_note_api(note_id):
    note = Note.query.get_or_404(note_id)

    if note.owner != current_user:
        return jsonify({"error": "Unauthorized"}), 403

    db.session.delete(note)
    db.session.commit()
    return jsonify({"message": "Note deleted"})
