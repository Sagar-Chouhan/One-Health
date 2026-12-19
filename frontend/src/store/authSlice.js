import { createSlice } from '@reduxjs/toolkit';
import { readStoredSession, SESSION_DURATION_MS } from './sessionStorage.js';

const EMPTY_SESSION = Object.freeze({});
const authSlice = createSlice({
  name: 'auth',
  initialState: () => ({ session: readStoredSession(), reason: null }),
  reducers: {
    sessionEstablished: {
      prepare(scope) {
        const now = Date.now();
        const duration = scope?.expiresIn ? scope.expiresIn * 1000 : SESSION_DURATION_MS;
        return { payload: { ...scope, loggedInAt: now, expiresAt: now + duration } };
      },
      reducer(state, action) {
        state.session = action.payload;
        state.reason = null;
      },
    },
    sessionRestored(state, action) {
      state.session = action.payload;
      state.reason = null;
    },
    sessionEnded(state, action) {
      state.session = null;
      state.reason = action.payload?.reason || null;
    },
  },
});

export const { sessionEstablished, sessionRestored, sessionEnded } = authSlice.actions;
export const selectSession = (state) => state.auth.session || EMPTY_SESSION;
export const selectSessionReason = (state) => state.auth.reason;
export const expireSessionIfNeeded = () => (dispatch, getState) => {
  const session = getState().auth.session;
  if (session?.expiresAt && Date.now() >= session.expiresAt) dispatch(sessionEnded({ reason: 'expired' }));
};
export default authSlice.reducer;
