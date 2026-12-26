import { useEffect } from "react";
import { Navigate, Outlet, useLocation } from "react-router-dom";
import { useDispatch, useSelector } from "react-redux";
import { selectSession, sessionEnded } from "@/store/authSlice.js";
import { useApiQuery } from "@/store/api.js";
import "@/features/cohv-module/Supervisor/supervisor.css";
import "@/features/district-module/district.css";

export default function StateRoutes() {
  const session = useSelector(selectSession);
  const location = useLocation();
  const dispatch = useDispatch();
  const signedIn = session.role === "state" && Boolean(session.adminId) && (!session.expiresAt || session.expiresAt > Date.now());
  const profile = useApiQuery("/api/state/me", {}, {
    auth: true, skip: !signedIn, refetchOnMountOrArgChange: true, refetchOnFocus: true,
  });
  useEffect(() => {
    if (profile.error?.status === 403) dispatch(sessionEnded());
  }, [dispatch, profile.error]);
  if (!signedIn) return <Navigate to="/" replace state={{ from: location }} />;
  if (profile.isLoading) return <main id="main" className="district-loading" role="status">Loading state portal…</main>;
  if (profile.isError) return <main id="main" className="district-loading"><p role="alert">{profile.error.message || "Unable to load state account."}</p><button className="fbtn" onClick={profile.refetch}>Retry</button></main>;
  return <Outlet context={profile.data} />;
}
