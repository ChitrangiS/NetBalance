import apiClient from "./apiClient";
import type { ExpenseResponse, ExpenseSummary, CreateExpenseRequest } from "../types/api";

export async function createExpense(
  groupId: number,
  data: CreateExpenseRequest
): Promise<ExpenseResponse> {
  const response = await apiClient.post<ExpenseResponse>(`/v1/groups/${groupId}/expenses/`, data);
  return response.data;
}

export async function listExpenses(groupId: number): Promise<ExpenseSummary[]> {
  const response = await apiClient.get<{ items: ExpenseSummary[] }>(`/v1/groups/${groupId}/expenses/`);
  return response.data.items;
}

export async function deleteExpense(groupId: number, expenseId: number): Promise<void> {
  await apiClient.delete(`/v1/groups/${groupId}/expenses/${expenseId}`);
}