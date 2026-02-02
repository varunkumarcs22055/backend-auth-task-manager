/**
 * Dashboard Page Component
 * Protected view for task management
 */
import { useState, useEffect, useCallback } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import { tasksAPI } from '../api/axios';
import TaskList from '../components/TaskList';
import TaskForm from '../components/TaskForm';

const Dashboard = () => {
    const [tasks, setTasks] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState('');
    const [success, setSuccess] = useState('');
    const [showForm, setShowForm] = useState(false);
    const [editingTask, setEditingTask] = useState(null);
    const [isSubmitting, setIsSubmitting] = useState(false);
    const [filter, setFilter] = useState('all');

    const { user, logout } = useAuth();
    const navigate = useNavigate();

    // Fetch tasks
    const fetchTasks = useCallback(async () => {
        try {
            setLoading(true);
            const response = await tasksAPI.list();
            setTasks(response.data.data || []);
            setError('');
        } catch (err) {
            setError('Failed to load tasks. Please try again.');
            console.error('Error fetching tasks:', err);
        } finally {
            setLoading(false);
        }
    }, []);

    useEffect(() => {
        fetchTasks();
    }, [fetchTasks]);

    // Clear messages after 3 seconds
    useEffect(() => {
        if (success) {
            const timer = setTimeout(() => setSuccess(''), 3000);
            return () => clearTimeout(timer);
        }
    }, [success]);

    const handleCreateTask = async (taskData) => {
        setIsSubmitting(true);
        try {
            const response = await tasksAPI.create(taskData);
            setTasks((prev) => [response.data.data, ...prev]);
            setSuccess('Task created successfully!');
            setShowForm(false);
            setError('');
        } catch (err) {
            const message = err.response?.data?.error?.message || 'Failed to create task';
            setError(message);
        } finally {
            setIsSubmitting(false);
        }
    };

    const handleUpdateTask = async (taskData) => {
        if (!editingTask) return;

        setIsSubmitting(true);
        try {
            const response = await tasksAPI.update(editingTask.id, taskData);
            setTasks((prev) =>
                prev.map((task) =>
                    task.id === editingTask.id ? response.data.data : task
                )
            );
            setSuccess('Task updated successfully!');
            setEditingTask(null);
            setShowForm(false);
            setError('');
        } catch (err) {
            const message = err.response?.data?.error?.message || 'Failed to update task';
            setError(message);
        } finally {
            setIsSubmitting(false);
        }
    };

    const handleDeleteTask = async (taskId) => {
        try {
            await tasksAPI.delete(taskId);
            setTasks((prev) => prev.filter((task) => task.id !== taskId));
            setSuccess('Task deleted successfully!');
            setError('');
        } catch (err) {
            const message = err.response?.data?.error?.message || 'Failed to delete task';
            setError(message);
        }
    };

    const handleStatusChange = async (taskId, newStatus) => {
        try {
            const response = await tasksAPI.partialUpdate(taskId, { status: newStatus });
            setTasks((prev) =>
                prev.map((task) =>
                    task.id === taskId ? response.data.data : task
                )
            );
            setError('');
        } catch (err) {
            const message = err.response?.data?.error?.message || 'Failed to update status';
            setError(message);
        }
    };

    const handleEdit = (task) => {
        setEditingTask(task);
        setShowForm(true);
    };

    const handleCloseForm = () => {
        setShowForm(false);
        setEditingTask(null);
    };

    const handleLogout = () => {
        logout();
        navigate('/login');
    };

    // Filter tasks
    const filteredTasks = tasks.filter((task) => {
        if (filter === 'all') return true;
        return task.status === filter;
    });

    const taskStats = {
        total: tasks.length,
        pending: tasks.filter((t) => t.status === 'pending').length,
        completed: tasks.filter((t) => t.status === 'completed').length,
    };

    return (
        <div className="dashboard">
            {/* Header */}
            <header className="dashboard-header">
                <div className="header-left">
                    <h1 className="logo">PrimeTrade</h1>
                </div>
                <div className="header-right">
                    <div className="user-info">
                        <span className="user-name">{user?.full_name || user?.email}</span>
                        <span className={`user-role ${user?.role?.toLowerCase()}`}>
                            {user?.role}
                        </span>
                    </div>
                    <button className="btn btn-ghost" onClick={handleLogout}>
                        Logout
                    </button>
                </div>
            </header>

            {/* Main Content */}
            <main className="dashboard-main">
                {/* Stats */}
                <div className="stats-grid">
                    <div className="stat-card">
                        <div className="stat-content">
                            <span className="stat-value">{taskStats.total}</span>
                            <span className="stat-label">Total Tasks</span>
                        </div>
                    </div>
                    <div className="stat-card">
                        <div className="stat-content">
                            <span className="stat-value">{taskStats.pending}</span>
                            <span className="stat-label">Pending</span>
                        </div>
                    </div>
                    <div className="stat-card">
                        <div className="stat-content">
                            <span className="stat-value">{taskStats.completed}</span>
                            <span className="stat-label">Completed</span>
                        </div>
                    </div>
                </div>

                {/* Alerts */}
                {error && (
                    <div className="alert alert-error">
                        {error}
                        <button className="alert-close" onClick={() => setError('')}>×</button>
                    </div>
                )}
                {success && (
                    <div className="alert alert-success">
                        {success}
                    </div>
                )}


                {/* Task Section */}
                <div className="task-section">
                    <div className="section-header">
                        <h2>My Tasks</h2>
                        <div className="section-actions">
                            <div className="filter-group">
                                <button
                                    className={`filter-btn ${filter === 'all' ? 'active' : ''}`}
                                    onClick={() => setFilter('all')}
                                >
                                    All
                                </button>
                                <button
                                    className={`filter-btn ${filter === 'pending' ? 'active' : ''}`}
                                    onClick={() => setFilter('pending')}
                                >
                                    Pending
                                </button>
                                <button
                                    className={`filter-btn ${filter === 'completed' ? 'active' : ''}`}
                                    onClick={() => setFilter('completed')}
                                >
                                    Completed
                                </button>
                            </div>
                            <button
                                className="btn btn-primary"
                                onClick={() => setShowForm(true)}
                            >
                                + New Task
                            </button>
                        </div>
                    </div>

                    {loading ? (
                        <div className="loading-container">
                            <div className="loading-spinner"></div>
                            <p>Loading tasks...</p>
                        </div>
                    ) : (
                        <TaskList
                            tasks={filteredTasks}
                            onEdit={handleEdit}
                            onDelete={handleDeleteTask}
                            onStatusChange={handleStatusChange}
                        />
                    )}
                </div>
            </main>

            {/* Task Form Modal */}
            {showForm && (
                <TaskForm
                    task={editingTask}
                    onSubmit={editingTask ? handleUpdateTask : handleCreateTask}
                    onCancel={handleCloseForm}
                    isSubmitting={isSubmitting}
                />
            )}

            {/* Footer */}
            <footer className="dashboard-footer">
                <p>
                    API Documentation:{' '}
                    <a href="http://127.0.0.1:8000/swagger/" target="_blank" rel="noopener noreferrer">
                        Swagger UI
                    </a>
                    {' | '}
                    <a href="http://127.0.0.1:8000/redoc/" target="_blank" rel="noopener noreferrer">
                        ReDoc
                    </a>
                </p>
            </footer>
        </div>
    );
};

export default Dashboard;
