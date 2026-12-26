import { useEffect, useState } from "react";
import { Navigate, Outlet, useLocation, useSearchParams } from "react-router-dom";
import { useDispatch, useSelector } from "react-redux";
import { selectSession, sessionEnded } from "@/store/authSlice.js";
import { useApiQuery } from "@/store/api.js";
import "@/features/cohv-module/Supervisor/supervisor.css";
import "@/features/district-module/district.css";

const ALL_AREAS = { stateCode: "", districtCode: "", stateName: "All states / UTs", districtName: "" };

export default function NohmRoutes() {
  const session = useSelector(selectSession);
  const location = useLocation();
  const dispatch = useDispatch();
  const [, setSearchParams] = useSearchParams();
  const [stateCode, setStateCode] = useState("");
  const [districtCode, setDistrictCode] = useState("");
  const [applied, setApplied] = useState(ALL_AREAS);
  const signedIn = session.role === "super" && Boolean(session.adminId) && (!session.expiresAt || session.expiresAt > Date.now());
  const options = { auth: true, skip: !signedIn, refetchOnMountOrArgChange: true, refetchOnFocus: true };
  const profile = useApiQuery("/api/nohm/me", {}, options);
  const states = useApiQuery("/api/nohm/states", {}, options);
  const districts = useApiQuery("/api/nohm/districts", { state_lgd_code: stateCode }, {
    ...options, skip: !signedIn || !stateCode,
  });
  useEffect(() => {
    if (profile.error?.status === 403 || states.error?.status === 403) dispatch(sessionEnded());
  }, [dispatch, profile.error, states.error]);
  if (!signedIn) return <Navigate to="/" replace state={{ from: location }} />;
  if (profile.isLoading) return <main id="main" className="district-loading" role="status">Loading NOHM / NCDC portal…</main>;
  if (profile.isError) return <main id="main" className="district-loading"><p role="alert">{profile.error.message || "Unable to load NOHM account."}</p><button className="fbtn" onClick={profile.refetch}>Retry</button></main>;
  const selected = states.data?.find((state) => String(state.state_lgd_code) === stateCode);
  const selectedDistrict = districts.currentData?.find((district) => String(district.district_lgd_code) === districtCode);
  const applyFilters = () => {
    if (states.isFetching || states.error || (stateCode && (districts.isFetching || districts.error))) return;
    setApplied({
      stateCode, districtCode,
      stateName: selected?.state_name || "All states / UTs",
      districtName: selectedDistrict?.district_name || "",
    });
    setSearchParams({});
  };
  const resetFilters = () => {
    setStateCode(""); setDistrictCode(""); setApplied(ALL_AREAS); setSearchParams({});
  };
  const context = {
    ...profile.data, portalMode: "nohm", state_lgd_code: applied.stateCode || null,
    state_name: applied.stateName,
    district_lgd_code: applied.districtCode || null,
    district_name: applied.districtName,
    stateFilter: {
      value: stateCode, states: states.data || [], loading: states.isFetching,
      error: states.error, retry: states.refetch,
      onChange: (value) => { setStateCode(value); setDistrictCode(""); },
      districtValue: districtCode, districts: districts.currentData || [],
      districtLoading: districts.isFetching, districtError: districts.error, retryDistricts: districts.refetch,
      onDistrictChange: setDistrictCode,
      onSearch: applyFilters, onReset: resetFilters,
      canReset: Boolean(stateCode || districtCode || applied.stateCode || applied.districtCode),
    },
  };
  return <Outlet key={`${applied.stateCode || "all"}-${applied.districtCode || "all"}`} context={context} />;
}
