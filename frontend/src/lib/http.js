const BASE = import.meta.env?.VITE_API_BASE || '';

export function apiUrl(path, params) {
  const origin = typeof window === 'undefined' ? 'http://localhost:8000' : window.location.origin;
  const url = new URL(String(path).replace(/^\/+/, ''), `${(BASE || origin).replace(/\/+$/, '')}/`);
  const entries = params instanceof URLSearchParams ? params.entries() : Object.entries(params || {});
  for (const [key, value] of entries) {
    if (value !== undefined && value !== null && value !== '') url.searchParams.set(key, value);
  }
  return url;
}

export async function httpRequest(path, { method = 'GET', token, params, body, signal } = {}) {
  const headers = {};
  if (token) headers.Authorization = `Bearer ${token}`;
  const isFormData = typeof FormData !== 'undefined' && body instanceof FormData;
  if (body !== undefined && !isFormData) headers['Content-Type'] = 'application/json';
  const response = await fetch(apiUrl(path, params), {
    method, headers, signal, cache: 'no-store',
    body: body === undefined || isFormData ? body : JSON.stringify(body),
  });
  if (response.status === 204) return null;
  let data;
  try { data = await response.json(); } catch { /* Error responses can be empty. */ }
  if (response.ok) return data;
  const detail = data?.detail || data?.message || data?.error;
  let message = response.statusText || 'Request failed';
  if (typeof detail === 'string') message = detail;
  else if (Array.isArray(detail)) {
    message = detail.map((item) => item.msg
      ? `${item.loc?.length ? item.loc.at(-1) + ': ' : ''}${item.msg}` : JSON.stringify(item)).join('; ');
  } else if (detail && typeof detail === 'object') message = detail.message || JSON.stringify(detail);
  throw Object.assign(new Error(message), { status: response.status, detail, body: data });
}
