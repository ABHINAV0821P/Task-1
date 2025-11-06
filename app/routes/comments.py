from flask import Blueprint, request, jsonify
from app.models import db
from app.models.task import Task
from app.models.comment import Comment
from app.models.task import Task

comments_bp = Blueprint('comments', __name__)

@comments_bp.route('/tasks/<int:task_id>/comments', methods=['POST'])
def create_comment(task_id):
    """Creates a new comment for a task."""
    task = Task.query.get_or_404(task_id)
    data = request.get_json()

    if not data or 'content' not in data or not data['content'].strip():
        return jsonify({'error': 'Content is required'}), 400

    new_comment = Comment(content=data['content'], task_id=task.id)
    db.session.add(new_comment)
    db.session.commit()

    return jsonify(new_comment.to_dict()), 201

@comments_bp.route('/tasks/<int:task_id>/comments', methods=['GET'])
def get_comments(task_id):
    """Gets all comments for a task."""
    # Ensure the parent task exists, otherwise return 404.
    # This is better than returning an empty list for a non-existent task.
    Task.query.get_or_404(task_id)
    comments = Comment.query.filter_by(task_id=task_id).order_by(Comment.created_at.asc()).all()
    return jsonify([comment.to_dict() for comment in comments]), 200

@comments_bp.route('/tasks/<int:task_id>/comments/<int:comment_id>', methods=['PUT'])
def update_comment(task_id, comment_id):
    """Updates a comment."""
    # Query for the comment ensuring it belongs to the correct task.
    comment = Comment.query.filter_by(id=comment_id, task_id=task_id).first_or_404()
    data = request.get_json()

    if not data or 'content' not in data or not data['content'].strip():
        return jsonify({'error': 'Content is required'}), 400

    comment.content = data['content']
    db.session.commit()

    return jsonify(comment.to_dict()), 200

@comments_bp.route('/tasks/<int:task_id>/comments/<int:comment_id>', methods=['DELETE'])
def delete_comment(task_id, comment_id):
    """Deletes a comment."""
    # Query for the comment ensuring it belongs to the correct task.
    comment = Comment.query.filter_by(id=comment_id, task_id=task_id).first_or_404()

    db.session.delete(comment)
    db.session.commit()

    return jsonify({'message': 'Comment deleted successfully'}), 200