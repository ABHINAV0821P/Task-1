import React, { useState } from 'react';
import axios from 'axios';

const CommentItem = ({ comment, taskId, onCommentUpdated }) => {
    const [isEditing, setIsEditing] = useState(false);
    const [editedContent, setEditedContent] = useState(comment.content);

    const handleSave = async () => {
        if (!editedContent.trim()) {
            alert('Comment content cannot be empty.');
            return;
        }
        try {
            // Use the correct API endpoint: /tasks/:taskId/comments/:commentId
            await axios.put(`/tasks/${taskId}/comments/${comment.id}`, { content: editedContent });
            setIsEditing(false);
            onCommentUpdated(); // Refresh the comment list in the parent
        } catch (error) {
            console.error('Error updating comment:', error);
            alert('Failed to update comment.');
        }
    };

    return (
        <li className="comment-item">
            {isEditing ? (
                <div className="comment-edit-form">
                    <input
                        type="text"
                        value={editedContent}
                        onChange={(e) => setEditedContent(e.target.value)}
                        className="comment-edit-input"
                    />
                    <div className="comment-edit-actions">
                        <button onClick={handleSave} className="save-btn">Save</button>
                        <button onClick={() => setIsEditing(false)} className="cancel-btn">Cancel</button>
                    </div>
                </div>
            ) : (
                <div className="comment-display">
                    <p className="comment-content">{comment.content}</p>
                    <div className="comment-actions">
                        <button onClick={() => setIsEditing(true)} className="edit-btn">Edit</button>
                        {/* Delete button can be added here later */}
                    </div>
                </div>
            )}
        </li>
    );
};

export default CommentItem;