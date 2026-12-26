import { lazy } from "react";
import { Route, Routes } from "react-router-dom";
import ProtectedRoute from "./ProtectedRoute.jsx";

const SupervisorDashboard = lazy(() => import("@/features/cohv-module/Supervisor/pages/SupervisorDashboardPage.jsx"));
const SupervisorApprovals = lazy(() => import("@/features/cohv-module/pages/SupervisorApprovals.jsx"));
const ReportPage = lazy(() => import("@/features/cohv-module/Report/pages/ReportPage.jsx"));
const ResourcePage = lazy(() => import("@/features/cohv-module/Resource/pages/ResourcePage.jsx"));
const NotFound = lazy(() => import("@/pages/NotFound.jsx"));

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
