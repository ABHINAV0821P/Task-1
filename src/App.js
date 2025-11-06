import React, { useState, useEffect } from 'react';
import axios from 'axios';
import TaskDetail from './components/TaskDetail'; // Corrected filename
import './App.css';

function App() {
  const [tasks, setTasks] = useState([]);
  const [newTaskTitle, setNewTaskTitle] = useState('');
  const [loading, setLoading] = useState(true);

  // Function to fetch all tasks from the backend
  const fetchTasks = async () => {
    try {
      const response = await axios.get('/tasks');
      setTasks(response.data);
    } catch (error) {
      console.error("Error fetching tasks:", error);
    } finally {
      setLoading(false);
    }
  };

  // Fetch tasks when the component first loads
  useEffect(() => {
    fetchTasks();
  }, []);

  // Handler for creating a new task
  const handleCreateTask = async (e) => {
    e.preventDefault();
    if (!newTaskTitle.trim()) {
      alert('Task title cannot be empty!');
      return;
    }
    try {
      await axios.post('/tasks', { title: newTaskTitle });
      setNewTaskTitle(''); // Clear the input
      fetchTasks(); // Refresh the task list
    } catch (error) {
      console.error("Error creating task:", error);
    }
  };

  return (
    <div className="App">
      <header className="App-header">
        <h1>Task and Comment App</h1>
      </header>
      <main className="App-main">
        <div className="task-creator">
          <h2>Create a New Task</h2>
          <form onSubmit={handleCreateTask}>
            <input
              type="text"
              value={newTaskTitle}
              onChange={(e) => setNewTaskTitle(e.target.value)}
              placeholder="Enter new task title"
            />
            <button type="submit">Add Task</button>
          </form>
        </div>

        <div className="task-list">
          <h2>Tasks</h2>
          {loading ? (
            <p>Loading tasks...</p>
          ) : tasks.length > 0 ? (
            tasks.map(task => (
              <div className="task-container" key={task.id}>
                <TaskDetail task={task} />
              </div>
            ))
          ) : (
            <p>No tasks found. Please create one!</p>
          )}
        </div>
      </main>
    </div>
  );
}

export default App;
