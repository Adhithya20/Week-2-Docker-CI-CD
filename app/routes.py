from flask import Blueprint, jsonify, request
from app import db
from app.models import Todo

main = Blueprint("main", __name__)


@main.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy"}), 200


@main.route("/todos", methods=["GET"])
def get_todos():
    todos = Todo.query.all()
    return jsonify([
        {
            "id": todo.id,
            "title": todo.title,
            "completed": todo.completed
        }
        for todo in todos
    ]), 200


@main.route("/todos", methods=["POST"])
def create_todo():
    data = request.get_json()

    if not data or not data.get("title"):
        return jsonify({"error": "Title is required"}), 400

    todo = Todo(title=data["title"])
    db.session.add(todo)
    db.session.commit()

    return jsonify({
        "id": todo.id,
        "title": todo.title,
        "completed": todo.completed
    }), 201
    