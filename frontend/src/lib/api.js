import { api, API_TAGS, getRequestArgs, queryTags } from '../store/api.js';
import { store } from '../store/store.js';
import { httpRequest } from './http.js';

// Master administration uses its own explicit token and bypasses supervisor auth.
export const requestJson = httpRequest;

export function clearApiCache(pathPrefix) {
  store.dispatch(api.util.invalidateTags(pathPrefix ? queryTags(pathPrefix) : API_TAGS));
}

function asError(error) {
  return Object.assign(new Error(error.message || 'Request failed'), error);
}

function abortable(promise, signal) {
  if (!signal) return promise;
  return new Promise((resolve, reject) => {
    const abort = () => reject(new DOMException('Request aborted', 'AbortError'));
    if (signal.aborted) { abort(); return; }
    signal.addEventListener('abort', abort, { once: true });
    promise.then(resolve, reject).finally(() => signal.removeEventListener('abort', abort));
  });
}

async function get(path, params, options = {}, auth = false) {
  if (options.signal?.aborted) throw new DOMException('Request aborted', 'AbortError');
  const request = store.dispatch(api.endpoints.getRequest.initiate(getRequestArgs(path, params, auth), {
    subscribe: false,
    forceRefetch: options.noCache || options.ttl === 0 ? true : (options.ttl === undefined ? 30 : options.ttl / 1000),
  }));
  try { return await abortable(request.unwrap(), options.signal); }
  catch (error) {
    if (error.name === 'AbortError') throw error;
    throw asError(error);
  }
}

export const apiGet = (path, params, options) => get(path, params, options);
export const apiAuthGet = (path, params, options) => get(path, params, options, true);

async function mutate(method, auth, path, body, options = {}) {
  if (options.signal?.aborted) throw new DOMException('Request aborted', 'AbortError');
  const request = store.dispatch(api.endpoints.mutateRequest.initiate({ method, auth, path, body }, { track: false }));
  const abort = () => request.abort();
  options.signal?.addEventListener('abort', abort, { once: true });
  try { return await request.unwrap(); }
  catch (error) { throw asError(error); }
  finally { options.signal?.removeEventListener('abort', abort); }
}

export const apiPost = (path, body, options) => mutate('POST', false, path, body, options);
export const apiPut = (path, body, options) => mutate('PUT', false, path, body, options);
export const apiDelete = (path, options) => mutate('DELETE', false, path, undefined, options);
export const apiAuthPost = (path, body, options) => mutate('POST', true, path, body, options);
export const apiAuthPut = (path, body, options) => mutate('PUT', true, path, body, options);
export const apiAuthPatch = (path, body, options) => mutate('PATCH', true, path, body, options);
export const apiAuthDelete = (path, options) => mutate('DELETE', true, path, undefined, options);
