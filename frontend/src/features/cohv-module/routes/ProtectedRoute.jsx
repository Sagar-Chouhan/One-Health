import { Navigate, Outlet, useLocation } from "react-router-dom";
import { useSelector } from "react-redux";
import { selectSession } from "../../../store/authSlice.js";

export default function ProtectedRoute({ requiredRole }) {
  const location = useLocation();
  const session = useSelector(selectSession);
  const authenticated = Boolean(
    session?.role === requiredRole && session?.supId && (!session.expiresAt || Date.now() < session.expiresAt),
  );

  if (!authenticated) {
    return <Navigate to="/" replace state={{ from: location }} />;
  }

  return <Outlet />;
}
