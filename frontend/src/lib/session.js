import { store } from '../store/store.js';
import { selectSession, sessionEstablished, sessionEnded } from '../store/authSlice.js';
export { SESSION_DURATION_MS } from '../store/sessionStorage.js';

// Compatibility helpers for services; React components subscribe with useSelector.
export function clearSession() {
  store.dispatch(sessionEnded());
}

export function getSession() {
  const session = selectSession(store.getState());
  if (session.expiresAt && Date.now() >= session.expiresAt) {
    store.dispatch(sessionEnded({ reason: 'expired' }));
    return {};
  }
  return session;
}

export function setSession(scope) {
  store.dispatch(sessionEstablished(scope));
}

export function isSupervisor(session = getSession()) {
  return Boolean(session.role === 'supervisor' && session.supId);
}
