import { clearApiCache, requestJson } from "../../lib/api.js";

const SESSION_KEY = "onehealth_master_session";
const ROOT = "/api/masters";

export const readMasterToken = () => sessionStorage.getItem(SESSION_KEY);

export function storeMasterToken(token) {
  if (token) sessionStorage.setItem(SESSION_KEY, token);
  else sessionStorage.removeItem(SESSION_KEY);
}

export function signInMaster(body) {
  return requestJson(`${ROOT}/session`, { method: "POST", body });
}

export function masterRequest(path = "", options = {}) {
  return requestJson(`${ROOT}${path}`, { ...options, token: readMasterToken() });
}

export async function mutateMaster(master, { method, key, body, params }) {
  const base = `/${master}`;
  const path = key == null ? base : `${base}/${encodeURIComponent(key)}`;
  const record = await masterRequest(path, { method, body, params });
  clearApiCache();
  return record;
}
