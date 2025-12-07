import React, { useState } from 'react';
import toast from 'react-hot-toast';
import TaskService, { TaskDTO } from 'frontend/services/task.service';

const taskService = new TaskService();

type Props = {
  tasks: TaskDTO[];
  accountId?: string;
  onUpdated?: (task: TaskDTO) => void;
  onDeleted?: (id: string) => void;
}

const TaskList: React.FC<Props> = ({ tasks, accountId, onUpdated, onDeleted }) => {
  const [deleting, setDeleting] = useState<Record<string, boolean>>({});
  const [updating, setUpdating] = useState<Record<string, boolean>>({});

  const handleDelete = async (id: string) => {
    if (!accountId) {
      toast.error('Missing account');
      return;
    }
    if (!confirm('Delete this task?')) return;
    setDeleting(prev => ({ ...prev, [id]: true }));
    try {
      await taskService.deleteTask(accountId, id);
      if (onDeleted) onDeleted(id);
      toast.success('Task deleted');
    } catch (err: any) {
      toast.error(err?.message || 'Failed to delete task');
    } finally {
      setDeleting(prev => ({ ...prev, [id]: false }));
    }
  };

  const handleEdit = async (t: TaskDTO) => {
    if (!accountId) {
      toast.error('Missing account');
      return;
    }
    const newTitle = prompt('New title', t.title);
    if (newTitle == null) return;
    setUpdating(prev => ({ ...prev, [t.id]: true }));
    try {
      const resp = await taskService.updateTask(accountId, t.id, { title: newTitle });
      const updated = resp && resp.data ? resp.data : resp;
      if (onUpdated) onUpdated(updated);
      toast.success('Task updated');
    } catch (err: any) {
      toast.error(err?.message || 'Failed to update task');
    } finally {
      setUpdating(prev => ({ ...prev, [t.id]: false }));
    }
  };

  return (
    <ul>
      {tasks.map(t => (
        <li key={t.id} className="mb-2 border p-2 rounded">
          <div className="flex items-center justify-between">
            <div>
              <strong>{t.title}</strong>
              <div className="text-sm text-gray-600">{t.description}</div>
            </div>
            <div className="space-x-2">
              <button onClick={() => handleEdit(t)} className="btn" disabled={!!updating[t.id]}>{updating[t.id] ? 'Saving...' : 'Edit'}</button>
              <button onClick={() => handleDelete(t.id)} className="btn btn-danger" disabled={!!deleting[t.id]}>{deleting[t.id] ? 'Deleting...' : 'Delete'}</button>
            </div>
          </div>
        </li>
      ))}
    </ul>
  );
};

export default TaskList;
