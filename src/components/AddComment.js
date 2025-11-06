import React, {useState} from 'react';
import axios from 'axios';

const AddComment = ({ taskId, onCommentAdded }) => {
    const [content, setContent] = useState('');

    const handleSubmit = async (e) => {
        e.preventDefault();
        try {
            await axios.post(`/tasks/${taskId}/comments`, { content });
            setContent('');
            onCommentAdded(); // Notify the parent component to refresh comments
        } catch (error) {
            console.error('Error adding comment:', error);
        }
    };

    return (
        <form onSubmit={handleSubmit}>
            <input
                type="text"
                value={content}
                onChange={(e) => setContent(e.target.value)}
                placeholder="Add a comment"
            />
            <button type="submit">Add Comment</button>
        </form>
    );
};

export default AddComment;
