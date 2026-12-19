import { configureStore, createListenerMiddleware, isAnyOf } from '@reduxjs/toolkit';
import { setupListeners } from '@reduxjs/toolkit/query';
import auth, { sessionEstablished, sessionRestored, sessionEnded } from './authSlice.js';
import { api } from './api.js';
import { persistSession } from './sessionStorage.js';

export function createAppStore() {
  const listener = createListenerMiddleware();
  listener.startListening({
    matcher: isAnyOf(sessionEstablished, sessionRestored, sessionEnded),
    effect(action, { dispatch, getState, getOriginalState }) {
      const previous = getOriginalState().auth.session;
      const session = getState().auth.session;
      persistSession(session);
      if (sessionEnded.match(action) || previous?.token !== session?.token || previous?.supId !== session?.supId
        || previous?.user !== session?.user || previous?.role !== session?.role) {
        dispatch(api.util.getRunningQueriesThunk()).forEach((request) => request.abort());
        dispatch(api.util.getRunningMutationsThunk()).forEach((request) => request.abort());
        dispatch(api.util.resetApiState());
      }
    },
  });
  const appStore = configureStore({
    reducer: { auth, [api.reducerPath]: api.reducer },
    middleware: (getDefaultMiddleware) => getDefaultMiddleware().prepend(listener.middleware).concat(api.middleware),
    devTools: import.meta.env?.DEV ?? false,
  });
  persistSession(appStore.getState().auth.session);
  return appStore;
}

export const store = createAppStore();
setupListeners(store.dispatch);
