import React from 'react';
import CommentList from './CommentList';
import AddComment from './AddComment';

const TaskDetail = ({ task }) => {
    return (
        <div>
            <h2>Task: {task.title}</h2>
            <p>{task.description}</p>
            <CommentList taskId={task.id} />
        </div>
    );
};

export default TaskDetail;
