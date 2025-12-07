import React, { useState } from 'react';
import toast from 'react-hot-toast';
import TaskService, { TaskDTO } from 'frontend/services/task.service';

const taskService = new TaskService();

type Props = {
  accountId?: string;
  onCreated?: (task: TaskDTO) => void;
}

const TaskForm: React.FC<Props> = ({ accountId, onCreated }) => {
  const [title, setTitle] = useState('');
  const [description, setDescription] = useState('');
  const [submitting, setSubmitting] = useState(false);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();

    if (!title.trim()) {
      toast.error('Title is required');
      return;
    }

    if (!accountId) {
      toast.error('Unable to create task: missing account');
      return;
    }

    setSubmitting(true);
    try {
      const resp = await taskService.createTask(accountId, { title: title.trim(), description: description.trim() });
      const created = resp && resp.data ? resp.data : resp;
      if (onCreated) onCreated(created);
      setTitle('');
      setDescription('');
      toast.success('Task created');
    } catch (err: any) {
      const msg = err?.message || 'Failed to create task';
      toast.error(msg);
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <form onSubmit={handleSubmit} className="mb-4">
      <div>
        <label className="block">Title</label>
        <input value={title} onChange={e => setTitle(e.target.value)} className="border p-2 w-full" />
      </div>
      <div className="mt-2">
        <label className="block">Description</label>
        <textarea value={description} onChange={e => setDescription(e.target.value)} className="border p-2 w-full" />
      </div>
      <div className="mt-2">
        <button type="submit" disabled={submitting} className="btn btn-primary">{submitting ? 'Saving...' : 'Add Task'}</button>
      </div>
    </form>
  );
};

export default TaskForm;
