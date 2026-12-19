import { createApi } from '@reduxjs/toolkit/query/react';
import { httpRequest } from '../lib/http.js';
import { sessionEnded } from './authSlice.js';

export const API_TAGS = [
  'Profile', 'Summary', 'Team', 'Registrations', 'Alerts', 'Verifications',
  'Referrals', 'Stories', 'Departments', 'Locations', 'Labels', 'Data',
];

export function getRequestArgs(path, params = {}, auth = false) {
  const entries = params instanceof URLSearchParams ? [...params.entries()] : Object.entries(params || {});
  return { path, params: Object.fromEntries(entries.filter(([, v]) => v !== '' && v != null)), auth };
}

export function queryTags(path) {
  if (path.includes('/verifications')) return ['Verifications'];
  if (path.includes('/registrations')) return ['Registrations'];
  if (path.includes('/alerts')) return ['Alerts'];
  if (path.includes('/summary')) return ['Summary'];
  if (path.includes('/team')) return ['Team'];
  if (path.endsWith('/supervisors/me')) return ['Profile'];
  if (path.includes('/referrals')) return ['Referrals'];
  if (path.includes('/success-stories')) return ['Stories'];
  if (path.includes('/departments')) return ['Departments'];
  if (path.includes('/locations') || path.includes('/by-location')) return ['Locations'];
  if (path.includes('master-')) return ['Labels'];
  return ['Data'];
}

function mutationTags(path) {
  if (path.includes('/auth/') || path.endsWith('/login')) return [];
  if (path.includes('/registrations/')) return ['Registrations', 'Summary', 'Team'];
  if (path.includes('/alerts/')) return ['Alerts', 'Summary'];
  if (path.includes('/verifications/')) return ['Verifications', 'Summary', 'Team', 'Referrals', 'Stories'];
  return [...new Set([...queryTags(path), 'Summary', 'Team', 'Verifications'])];
}

async function baseQuery({ path, params, method, body, auth = false }, api) {
  const session = api.getState().auth.session;
  const token = auth ? session?.token : undefined;
  if (auth && (!token || (session.expiresAt && Date.now() >= session.expiresAt))) {
    if (session) api.dispatch(sessionEnded({ reason: 'expired' }));
    return { error: { status: 401, message: 'Please sign in again.' } };
  }
  try {
    return { data: await httpRequest(path, { method, body, params, token, signal: api.signal }) };
  } catch (error) {
    if (auth && error.status === 401 && api.getState().auth.session?.token === token) {
      api.dispatch(sessionEnded({ reason: 'expired' }));
    }
    return { error: { status: error.status || 'FETCH_ERROR', message: error.message, detail: error.detail } };
  }
}

export const api = createApi({
  reducerPath: 'api',
  baseQuery,
  tagTypes: API_TAGS,
  keepUnusedDataFor: 60,
  refetchOnMountOrArgChange: 30,
  refetchOnReconnect: true,
  endpoints: (builder) => ({
    getRequest: builder.query({
      query: (args) => args,
      providesTags: (_data, _error, { path }) => queryTags(path),
    }),
    mutateRequest: builder.mutation({
      query: (args) => args,
      invalidatesTags: (_data, error, { path }) => error ? [] : mutationTags(path),
    }),
  }),
});

// Hooks and existing services use the same endpoint and cache key.
export function useApiQuery(path, params, { auth = false, ...options } = {}) {
  return api.useGetRequestQuery(getRequestArgs(path, params, auth), options);
}
