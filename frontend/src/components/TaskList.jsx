/**
 * Task List Component
 * Displays user's tasks with status indicators
 */
import { useState } from 'react';

const TaskList = ({ tasks, onEdit, onDelete, onStatusChange }) => {
    const [deletingId, setDeletingId] = useState(null);

    const handleDelete = async (taskId) => {
        if (window.confirm('Are you sure you want to delete this task?')) {
            setDeletingId(taskId);
            await onDelete(taskId);
            setDeletingId(null);
        }
    };

    if (tasks.length === 0) {
        return (
            <div className="empty-state">
                <div className="empty-icon"></div>
                <h3>No tasks yet</h3>
                <p>Create your first task to get started!</p>
            </div>
        );
    }

    return (
        <div className="task-list">
            {tasks.map((task) => (
                <div
                    key={task.id}
                    className={`task-card ${task.status === 'completed' ? 'completed' : ''}`}
                >
                    <div className="task-header">
                        <div className="task-checkbox">
                            <input
                                type="checkbox"
                                checked={task.status === 'completed'}
                                onChange={() => onStatusChange(task.id, task.status === 'completed' ? 'pending' : 'completed')}
                                id={`task-${task.id}`}
                            />
                            <label htmlFor={`task-${task.id}`} className="checkmark"></label>
                        </div>
                        <div className="task-content">
                            <h3 className="task-title">{task.title}</h3>
                            {task.description && (
                                <p className="task-description">{task.description}</p>
                            )}
                            <div className="task-meta">
                                <span className={`status-badge ${task.status}`}>
                                    {task.status}
                                </span>
                                <span className="task-date">
                                    {new Date(task.created_at).toLocaleDateString()}
                                </span>
                            </div>
                        </div>
                    </div>
                    <div className="task-actions">
                        <button
                            className="btn-icon edit"
                            onClick={() => onEdit(task)}
                            title="Edit task"
                        >
                            Edit
                        </button>
                        <button
                            className="btn-icon delete"
                            onClick={() => handleDelete(task.id)}
                            disabled={deletingId === task.id}
                            title="Delete task"
                        >
                            {deletingId === task.id ? '...' : 'Delete'}
                        </button>
                    </div>
                </div>
            ))}
        </div>
    );
};

export default TaskList;
