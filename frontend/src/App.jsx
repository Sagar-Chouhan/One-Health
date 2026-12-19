import { useEffect } from "react";
import { useNavigate } from "react-router-dom";
import { useDispatch, useSelector } from "react-redux";
import { IconSprite } from "./lib/icons.jsx";
import { selectSession, selectSessionReason, expireSessionIfNeeded, sessionRestored } from "./store/authSlice.js";
import { readStoredSession } from "./store/sessionStorage.js";
import AppRoutes from "./routes/AppRoutes.jsx";
import { ToastProvider, useToast } from "./shell/ToastContext.jsx";

function SessionWatcher() {
  const navigate = useNavigate();
  const dispatch = useDispatch();
  const session = useSelector(selectSession);
  const reason = useSelector(selectSessionReason);
  const toast = useToast();

  useEffect(() => {
    if (!session.expiresAt) return;
    const timeout = setTimeout(() => dispatch(expireSessionIfNeeded()), Math.max(0, session.expiresAt - Date.now()));
    return () => clearTimeout(timeout);
  }, [dispatch, session.expiresAt]);

  useEffect(() => {
    const handleVisibility = () => {
      if (document.visibilityState === "visible") {
        dispatch(expireSessionIfNeeded());
      }
    };
    document.addEventListener("visibilitychange", handleVisibility);

    return () => {
      document.removeEventListener("visibilitychange", handleVisibility);
    };
  }, [dispatch]);

  useEffect(() => {
    if (reason !== "expired") return;
    toast("Your session has expired. Please sign in again.");
    navigate("/", { replace: true });
  }, [reason, navigate, toast]);

  useEffect(() => {
    const syncSession = (event) => {
      if (event.key !== "oh_session" && event.key !== null) return;
      dispatch(sessionRestored(readStoredSession({ localOnly: true })));
    };
    window.addEventListener("storage", syncSession);
    return () => window.removeEventListener("storage", syncSession);
  }, [dispatch]);

  return null;
}

export default function App() {
  return (
    <ToastProvider>
      <IconSprite />
      <SessionWatcher />
      <a
        className="sr-only focus:not-sr-only focus:fixed focus:left-2 focus:top-2 focus:z-50 focus:bg-white focus:text-slate-900 focus:px-3 focus:py-2 focus:rounded-md focus:shadow-md focus:outline-none"
        href="#main"
      >
        Skip to main content
      </a>
      <AppRoutes />
    </ToastProvider>
  );
}

