import React, { Suspense, lazy } from "react";
import { Route, Routes } from "react-router-dom";

// Route-based code splitting with React.lazy
const Login = lazy(() => import("../components/auth/Login.jsx"));
const ForgotPassword = lazy(() => import("../components/auth/ForgotPassword.jsx"));
const ResetPassword = lazy(() => import("../components/auth/ResetPassword.jsx"));
const CohvRoutes = lazy(() => import("../features/cohv-module/index.js"));
const MasterLogin = lazy(() => import("../features/Masters/MasterLogin.jsx"));
const MastersPage = lazy(() => import("../features/Masters/MastersPage.jsx"));
const DistrictRoutes = lazy(() => import("../features/district-module/DistrictRoutes.jsx"));
const DistrictDashboard = lazy(() => import("../features/district-module/pages/DistrictDashboard.jsx"));
const DistrictTeam = lazy(() => import("../features/district-module/pages/DistrictTeam.jsx"));
const DistrictApprovals = lazy(() => import("../features/district-module/pages/DistrictApprovals.jsx"));
const DistrictReports = lazy(() => import("../features/district-module/pages/DistrictReports.jsx"));
const DistrictResources = lazy(() => import("../features/district-module/pages/DistrictResources.jsx"));

function RouteFallback() {
  return (
    <div
      className="flex flex-col items-center justify-center min-h-[50vh] p-8 text-center"
      role="status"
      aria-live="polite"
    >
      <div className="w-8 h-8 rounded-full border-2 border-slate-200 border-t-[#b85c78] animate-spin mb-3" />
      <span className="text-xs text-slate-500 font-medium tracking-wide">Loading…</span>
    </div>
  );
}

export default function AppRoutes() {
  return (
    <Suspense fallback={<RouteFallback />}>
      <Routes>
        <Route path="/" element={<Login />} />
        <Route path="/forgot-password" element={<ForgotPassword />} />
        <Route path="/reset-password" element={<ResetPassword />} />
        <Route path="/super-admin/login" element={<MasterLogin />} />
        <Route path="/super-admin/masters" element={<MastersPage />} />
        <Route element={<DistrictRoutes />}>
          <Route path="/district-dashboard" element={<DistrictDashboard />} />
          <Route path="/district-team" element={<DistrictTeam />} />
          <Route path="/district-approvals" element={<DistrictApprovals />} />
          <Route path="/district-reports" element={<DistrictReports />} />
          <Route path="/district-resources" element={<DistrictResources />} />
        </Route>
        <Route path="/*" element={<CohvRoutes />} />
      </Routes>
    </Suspense>
  );
}
