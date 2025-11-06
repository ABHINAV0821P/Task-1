import React, {useState, useEffect} from 'react';
import axios from 'axios';
import AddComment from './AddComment';
import CommentItem from './CommentItem';

const CommentList = ({ taskId }) => {
    const [comments, setComments] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    useEffect(() => {
        fetchComments();
    }, [taskId]); // eslint-disable-line react-hooks/exhaustive-deps

    const fetchComments = async () => {
        try {
            setLoading(true);
            setError(null);
            const response = await axios.get(`/tasks/${taskId}/comments`);
            setComments(response.data);
        } catch(error) {
            console.error('Error fetching comments:', error);
            setError('Could not load comments.');
        } finally {
            setLoading(false);
        }
    };

    if (loading) {
        return <p>Loading comments...</p>;
    }

    if (error) {
        return <p style={{ color: 'red' }}>{error}</p>;
    }

    return (
        <div>
            <h3>Comments</h3>
            <ul>
                {comments.map(comment => (
                    <CommentItem
                        key={comment.id}
                        comment={comment}
                        taskId={taskId}
                        onCommentUpdated={fetchComments}
                    />
                ))} 
                {comments.length === 0 && !loading && <li>No comments yet.</li>}
            </ul>
            <AddComment taskId={taskId} onCommentAdded={fetchComments} />
        </div>
    );
};

export default CommentList;
