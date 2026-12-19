import { lazy } from "react";
import { Route, Routes } from "react-router-dom";
import ProtectedRoute from "./ProtectedRoute.jsx";

const SupervisorDashboard = lazy(() => import("../Supervisor/pages/SupervisorDashboardPage.jsx"));
const SupervisorApprovals = lazy(() => import("../pages/SupervisorApprovals.jsx"));
const ReportPage = lazy(() => import("../Report/pages/ReportPage.jsx"));
const ResourcePage = lazy(() => import("../Resource/pages/ResourcePage.jsx"));
const NotFound = lazy(() => import("../../../pages/NotFound.jsx"));

export default function CohvRoutes() {
  return (
    <Routes>
      <Route element={<ProtectedRoute requiredRole="supervisor" />}>
        <Route path="/supervisor-dashboard" element={<SupervisorDashboard />} />
        <Route path="/supervisor-approvals" element={<SupervisorApprovals />} />
        <Route path="/supervisor-reports" element={<ReportPage />} />
        <Route path="/supervisor-resources" element={<ResourcePage />} />
      </Route>

      <Route path="/resources" element={<ResourcePage />} />
      <Route path="*" element={<NotFound />} />
    </Routes>
  );
}
