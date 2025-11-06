import pytest
import json
from app.app import create_app
from app.models import db
from app.models.task import Task
from app.models.comment import Comment

# Fixture to create a test client for the Flask app
@pytest.fixture
def client():
    app = create_app()
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:' # Use in-memory SQLite for tests
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
        yield client
        with app.app_context():
            db.drop_all()

# Fixture to create a sample task for testing comments
@pytest.fixture
def sample_task(client):
    with client.application.app_context():
        task = Task(title='Test Task for Comments', description='This is a task to add comments to.')
        db.session.add(task)
        db.session.commit()
        db.session.refresh(task) # Ensure the ID is loaded and object is fresh
        return task.id # Return the ID instead of the detached object

def test_create_comment(client, sample_task):
    """Test creating a new comment for a task."""
    response = client.post(f'/tasks/{sample_task}/comments',
                           data=json.dumps({'content': 'This is a test comment.'}),
                           content_type='application/json')
    assert response.status_code == 201
    data = json.loads(response.data)
    assert 'id' in data
    assert data['content'] == 'This is a test comment.'
    assert data['task_id'] == sample_task

def test_create_comment_missing_content(client, sample_task):
    """Test creating a comment with missing content."""
    response = client.post(f'/tasks/{sample_task}/comments',
                           data=json.dumps({}),
                           content_type='application/json')
    assert response.status_code == 400
    assert json.loads(response.data)['error'] == 'Content is required'

def test_get_comments_for_task(client, sample_task):
    """Test retrieving all comments for a specific task."""
    with client.application.app_context():
        comment1 = Comment(content='First comment', task_id=sample_task)
        comment2 = Comment(content='Second comment', task_id=sample_task)
        db.session.add_all([comment1, comment2])
        db.session.commit()

    response = client.get(f'/tasks/{sample_task}/comments')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert len(data) == 2
    assert data[0]['content'] == 'First comment'
    assert data[1]['content'] == 'Second comment'

def test_get_comments_for_nonexistent_task(client):
    """Test retrieving comments for a task that does not exist."""
    response = client.get('/tasks/999/comments')
    assert response.status_code == 404

def test_update_comment(client, sample_task):
    """Test updating an existing comment."""
    with client.application.app_context():
        comment = Comment(content='Original content', task_id=sample_task)
        db.session.add(comment)
        db.session.commit()
        comment_id = comment.id

    response = client.put(f'/tasks/{sample_task}/comments/{comment_id}',
                          data=json.dumps({'content': 'Updated content'}),
                          content_type='application/json')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['content'] == 'Updated content'

def test_update_comment_nonexistent(client, sample_task):
    """Test updating a comment that does not exist."""
    response = client.put(f'/tasks/{sample_task}/comments/999',
                          data=json.dumps({'content': 'Updated content'}),
                          content_type='application/json')
    assert response.status_code == 404

def test_delete_comment(client, sample_task):
    """Test deleting a comment."""
    with client.application.app_context():
        comment = Comment(content='To be deleted', task_id=sample_task)
        db.session.add(comment)
        db.session.commit()
        comment_id = comment.id

    response = client.delete(f'/tasks/{sample_task}/comments/{comment_id}')
    assert response.status_code == 200
    assert json.loads(response.data)['message'] == 'Comment deleted successfully'

    # Verify the comment is actually deleted
    with client.application.app_context():
        deleted_comment = Comment.query.get(comment_id)
        assert deleted_comment is None
