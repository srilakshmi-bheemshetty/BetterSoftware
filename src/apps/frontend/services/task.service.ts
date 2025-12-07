import { ApiResponse } from 'frontend/types';

const API_ROOT = '/api';

export type TaskDTO = {
  id: string;
  account_id: string;
  title: string;
  description?: string;
  created_at?: string;
};

export default class TaskService {
  async listTasks(accountId: string) : Promise<ApiResponse<{items: TaskDTO[]; total_count:number}>> {
    const res = await fetch(`${API_ROOT}/accounts/${accountId}/tasks`, { credentials: 'same-origin' });
    const data = await res.json();
    return { data } as ApiResponse<any>;
  }

  async createTask(accountId: string, body: {title:string; description?:string}){
    const res = await fetch(`${API_ROOT}/accounts/${accountId}/tasks`, {
      method: 'POST',
      headers: {'Content-Type':'application/json'},
      credentials: 'same-origin',
      body: JSON.stringify(body),
    });
    return res.json();
  }

  async updateTask(accountId:string, taskId:string, body:{title?:string; description?:string}){
    const res = await fetch(`${API_ROOT}/accounts/${accountId}/tasks/${taskId}`, {
      method: 'PATCH',
      headers: {'Content-Type':'application/json'},
      credentials: 'same-origin',
      body: JSON.stringify(body),
    });
    return res.json();
  }

  async deleteTask(accountId:string, taskId:string){
    const res = await fetch(`${API_ROOT}/accounts/${accountId}/tasks/${taskId}`, {
      method: 'DELETE',
      credentials: 'same-origin',
    });
    return res.json();
  }
}
