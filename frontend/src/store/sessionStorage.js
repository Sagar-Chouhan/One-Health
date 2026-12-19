export const SESSION_DURATION_MS = 2 * 24 * 60 * 60 * 1000;
const SESSION_KEYS = ['oh_session', 'oh_role', 'oh_user', 'oh_token', 'oh_expires_at'];

function storages(localOnly = false) {
  const available = [];
  for (const name of localOnly ? ['localStorage'] : ['localStorage', 'sessionStorage']) {
    try { if (globalThis[name]?.getItem) available.push(globalThis[name]); }
    catch { /* Browser storage may be disabled. */ }
  }
  return available;
}

export function readStoredSession({ localOnly = false } = {}) {
  for (const storage of storages(localOnly)) {
    try {
      const session = JSON.parse(storage.getItem('oh_session'));
      if (!session || typeof session !== 'object' || Array.isArray(session)) continue;
      const expiresAt = session.expiresAt || Number(storage.getItem('oh_expires_at'));
      if (expiresAt && Date.now() >= expiresAt) return null;
      return { ...session, expiresAt };
    } catch { /* Try the next available storage. */ }
  }
  return null;
}

export function persistSession(session) {
  for (const storage of storages()) {
    try {
      if (!session) {
        SESSION_KEYS.forEach((key) => storage.removeItem(key));
        continue;
      }
      storage.setItem('oh_session', JSON.stringify(session));
      storage.setItem('oh_role', session.role || '');
      storage.setItem('oh_user', session.user || '');
      storage.setItem('oh_expires_at', String(session.expiresAt || ''));
      if (session.token) storage.setItem('oh_token', session.token);
      else storage.removeItem('oh_token');
    } catch { /* Redux remains usable when storage is unavailable. */ }
  }
}
