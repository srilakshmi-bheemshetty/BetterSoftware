import React, { useEffect, useState } from 'react';
import TaskService, { TaskDTO } from 'frontend/services/task.service';
import { useAccountContext } from 'frontend/contexts';
import TaskForm from 'frontend/components/tasks/TaskForm';
import TaskList from 'frontend/components/tasks/TaskList';

const taskService = new TaskService();

const TasksPage: React.FC = () => {
  const { getAccountDetails } = useAccountContext();
  const [account, setAccount] = useState<any>(null);
  const [tasks, setTasks] = useState<TaskDTO[]>([]);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    let mounted = true;
    const load = async () => {
      setLoading(true);
      const acc = await getAccountDetails();
      setAccount(acc);
      const resp = await taskService.listTasks(acc.id);
      if (mounted) setTasks(resp.data.items || []);
      setLoading(false);
    };
    load();
    return () => { mounted = false };
  }, [getAccountDetails]);

  const handleCreated = (task: TaskDTO) => {
    setTasks(prev => [task, ...prev]);
  };

  const handleUpdated = (updated: TaskDTO) => {
    setTasks(prev => prev.map(t => t.id === updated.id ? updated : t));
  };

  const handleDeleted = (deletedId: string) => {
    setTasks(prev => prev.filter(t => t.id !== deletedId));
  };

  return (
    <div className="p-6">
      <h2 className="text-2xl mb-4">Tasks</h2>
      <TaskForm accountId={account?.id} onCreated={handleCreated} />
      {loading ? <div>Loading...</div> : (
        <div>
          {tasks.length === 0 ? <div>No tasks</div> : <TaskList tasks={tasks} onUpdated={handleUpdated} onDeleted={handleDeleted} accountId={account?.id} />}
        </div>
      )}
    </div>
  );
};

export default TasksPage;
