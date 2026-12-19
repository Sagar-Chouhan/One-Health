import { useEffect, useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { apiPost } from "../../lib/api.js";
import { Icon } from "../../lib/icons.jsx";
import { setSession } from "../../lib/session.js";
import { useSelector } from "react-redux";
import { selectSession } from "../../store/authSlice.js";
import { useApiQuery } from "../../store/api.js";
import { ShellBottom, ShellTop } from "../../shell/Shell.jsx";
import { useToast } from "../../shell/ToastContext.jsx";

const ROLES = [
  { id: "super", icon: "shield", label: "NOHM / NCDC", name: "NOHM / NCDC" },
  { id: "ministry", icon: "landmark", label: "Department", name: "Department" },
  { id: "state", icon: "map", label: "State Nodal", name: "State Nodal Officer" },
  { id: "district", icon: "pin", label: "District Nodal", name: "District Nodal Officer" },
  { id: "block", icon: "home", label: "Block Nodal", name: "Block Nodal Officer" },
  { id: "supervisor", icon: "users", label: "COHV Supervisor", name: "COHV Supervisor" },
];

const ROLE_NAMES = Object.fromEntries(ROLES.map(({ id, name }) => [id, name]));

const MINISTRIES = [
  ["mohfw", "Ministry of Health and Family Welfare"],
  ["dahd", "Department of Animal Husbandry & Dairying"],
  ["forest", "Ministry of Environment, Forest and Climate Change"],
  ["imd", "India Meteorological Department"],
  ["icar", "Indian Council of Agricultural Research"],
  ["municipal", "Municipal Corporation"],
  ["fssai", "Food Safety and Standards Authority of India"],
  ["pcb", "Pollution Control Board"],
];

const DEMO_ACCOUNTS = {
  "mohfw@onehealth.in": { password: "mohfw@oh2026", role: "ministry", ministry: "mohfw" },
  "dahd@onehealth.in": { password: "dahd@oh2026", role: "ministry", ministry: "dahd" },
  "forest@onehealth.in": { password: "forest@oh2026", role: "ministry", ministry: "forest" },
};

function RoleSelector({ selectedRole, onChange }) {
  return (
    <div className="grid grid-cols-3 gap-2 mb-4" role="radiogroup" aria-label="Access level">
      {ROLES.map((role) => {
        const isChecked = selectedRole === role.id;
        return (
          <button
            key={role.id}
            type="button"
            className={`flex flex-col items-center justify-center gap-1.5 min-h-[58px] p-2 rounded-lg border text-xs font-semibold cursor-pointer transition-all ${isChecked
              ? "!bg-[#802b48] !border-[#802b48] !text-white shadow-xs"
              : "bg-white border-slate-200 text-slate-700 hover:bg-slate-50 hover:border-slate-300"
              }`}
            role="radio"
            aria-checked={isChecked}
            tabIndex={!selectedRole || isChecked ? 0 : -1}
            onClick={() => onChange(role.id)}
          >
            <Icon
              name={role.icon}
              className={`w-[18px] h-[18px] ${isChecked ? "!text-white !stroke-white" : "text-slate-500"
                }`}
            />
            <span className={isChecked ? "!text-white font-bold" : ""}>{role.label}</span>
          </button>
        );
      })}
    </div>
  );
}

function MinistrySelector({ ministry, onChange }) {
  return (
    <div className="mb-3 text-left">
      <label htmlFor="ministry" className="block text-xs font-semibold text-slate-700 mb-1">
        Your department
      </label>
      <div className="relative">
        <Icon name="building" className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-slate-400 pointer-events-none" />
        <select
          id="ministry"
          className="w-full h-10 px-3 pl-10 rounded-md border border-slate-300 bg-white text-slate-900 text-sm focus:outline-none focus:border-[#802b48] focus:ring-2 focus:ring-[#802b48]/20 transition-all cursor-pointer"
          value={ministry}
          onChange={(event) => onChange(event.target.value)}
        >
          <option value="">Select your department</option>
          {MINISTRIES.map(([value, label]) => (
            <option key={value} value={value}>
              {label}
            </option>
          ))}
        </select>
      </div>
    </div>
  );
}

function SupervisorPosting({ location, options, onState, onDistrict, onPerson }) {
  const { stateCode, districtCode, person } = location;
  const { states, districts, supervisors } = options;
  const [open, setOpen] = useState(false);
  const selected = supervisors.find((item) => String(item.supervisor_id) === String(person));
  useEffect(() => setOpen(false), [stateCode, districtCode]);
  const supervisorLabel = (item) => [item.supervisor_name, item.designation, item.department_name || item.cohv_type].filter(Boolean).join(" · ");

  return (
    <div className="mb-3 text-left">
      <label htmlFor="supervisor" className="block text-xs font-semibold text-slate-700 mb-1">
        Your posting
      </label>
      <div className="grid grid-cols-2 gap-2 mb-2">
        <select
          className="w-full h-9 px-2 rounded-md border border-slate-300 bg-white text-slate-900 text-xs focus:outline-none focus:border-[#802b48] focus:ring-2 focus:ring-[#802b48]/20 transition-all cursor-pointer"
          aria-label="State"
          value={stateCode}
          onChange={(event) => onState(event.target.value)}
        >
          <option value="">State</option>
          {states.map((state) => (
            <option key={state.state_lgd_code} value={state.state_lgd_code}>
              {state.state_name}
            </option>
          ))}
        </select>
        <select
          className="w-full h-9 px-2 rounded-md border border-slate-300 bg-white text-slate-900 text-xs focus:outline-none focus:border-[#802b48] focus:ring-2 focus:ring-[#802b48]/20 transition-all cursor-pointer disabled:bg-slate-100 disabled:text-slate-400"
          aria-label="District"
          value={districtCode}
          disabled={!stateCode}
          onChange={(event) => onDistrict(event.target.value)}
        >
          <option value="">District</option>
          {districts.map((district) => (
            <option key={district.district_lgd_code} value={district.district_lgd_code}>
              {district.district_name}
            </option>
          ))}
        </select>
      </div>
      <div className="relative" onBlur={(event) => {
        if (!event.currentTarget.contains(event.relatedTarget)) setOpen(false);
      }} onKeyDown={(event) => { if (event.key === "Escape") setOpen(false); }}>
        <button
          id="supervisor"
          type="button"
          aria-expanded={open}
          aria-controls={open ? "supervisor-options" : undefined}
          disabled={!districtCode || !supervisors.length}
          onClick={() => setOpen((current) => !current)}
          className="relative w-full h-10 px-3 pl-10 pr-8 rounded-md border border-slate-300 bg-white text-slate-900 text-sm text-left focus:outline-none focus:border-[#802b48] focus:ring-2 focus:ring-[#802b48]/20 cursor-pointer disabled:bg-slate-100 disabled:text-slate-400"
        >
          <Icon name="user" className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-slate-400 pointer-events-none" />
          <span className="block truncate">{!districtCode ? "Choose state and district first" : !supervisors.length ? "No supervisors in this district" : selected ? supervisorLabel(selected) : "Select supervisor"}</span>
          <span aria-hidden="true" className="absolute right-3 top-1/2 -translate-y-1/2">▾</span>
        </button>
        {open && districtCode && supervisors.length > 0 && (
          <div id="supervisor-options" className="absolute top-full left-0 right-0 z-50 mt-1 max-h-60 overflow-y-auto rounded-md border border-slate-300 bg-white shadow-lg">
            {supervisors.map((supervisor) => (
              <button
                key={supervisor.supervisor_id}
                type="button"
                aria-pressed={String(person) === String(supervisor.supervisor_id)}
                className="block w-full px-3 py-2 text-left text-sm text-slate-900 hover:bg-slate-100 focus:bg-slate-100 cursor-pointer"
                onClick={() => { onPerson(String(supervisor.supervisor_id)); setOpen(false); }}
              >
                {supervisorLabel(supervisor)}
              </button>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}

function CredentialsFields({ role, email, password, showPassword, onEmailChange, onPasswordChange, onTogglePassword }) {
  return (
    <>
      <div className="mb-3 text-left">
        <label htmlFor="email" className="block text-xs font-semibold text-slate-700 mb-1">
          {role === "supervisor" ? "E-mail" : "Login ID"}
        </label>
        <div className="relative">
          <Icon name="mail" className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-slate-400 pointer-events-none" />
          <input
            id="email"
            name="email"
            className="w-full h-10 px-3 pl-10 rounded-md border border-slate-300 bg-white text-slate-900 text-sm focus:outline-none focus:border-[#802b48] focus:ring-2 focus:ring-[#802b48]/20 transition-all placeholder:text-slate-400"
            type="text"
            placeholder={role === "supervisor" ? "name@onehealth.in" : "admin@onehealth.in"}
            autoComplete="off"
            autoCorrect="off"
            autoCapitalize="none"
            spellCheck="false"
            value={email}
            onChange={onEmailChange}
          />
        </div>
      </div>
      <div className="mb-3 text-left">
        <label htmlFor="password" className="block text-xs font-semibold text-slate-700 mb-1">
          Password
        </label>
        <div className="relative">
          <Icon name="lock" className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-slate-400 pointer-events-none" />
          <input
            id="password"
            name="password"
            className="w-full h-10 px-3 pl-10 pr-11 rounded-md border border-slate-300 bg-white text-slate-900 text-sm focus:outline-none focus:border-[#802b48] focus:ring-2 focus:ring-[#802b48]/20 transition-all placeholder:text-slate-400"
            type={showPassword ? "text" : "password"}
            placeholder="Enter your password"
            autoComplete="new-password"
            value={password}
            onChange={onPasswordChange}
          />
          <button
            type="button"
            className="absolute right-1.5 top-1/2 -translate-y-1/2 w-8 h-8 rounded flex items-center justify-center text-slate-400 hover:text-slate-700 bg-transparent border-0 cursor-pointer transition-colors"
            aria-label={showPassword ? "Hide password" : "Show password"}
            aria-pressed={showPassword}
            onClick={onTogglePassword}
          >
            <Icon name={showPassword ? "eye-off" : "eye"} className="w-4.5 h-4.5" />
          </button>
        </div>
      </div>
    </>
  );
}

export default function Login() {
  const navigate = useNavigate();
  const toast = useToast();
  const [role, setRole] = useState("");
  const [ministry, setMinistry] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [showPassword, setShowPassword] = useState(false);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const [location, setLocation] = useState({ stateCode: "", districtCode: "", person: "" });
  const session = useSelector(selectSession);
  const statesQuery = useApiQuery("/api/locations/states", {}, { skip: role !== "supervisor", refetchOnMountOrArgChange: true });
  const districtsQuery = useApiQuery("/api/locations/districts", { state_lgd_code: location.stateCode }, {
    skip: role !== "supervisor" || !location.stateCode, refetchOnMountOrArgChange: true,
  });
  const supervisorsQuery = useApiQuery("/api/supervisors/by-location", {
    state_lgd_code: location.stateCode, district_lgd_code: location.districtCode,
  }, { skip: role !== "supervisor" || !location.stateCode || !location.districtCode, refetchOnMountOrArgChange: true });
  const states = statesQuery.currentData || [];
  const districts = districtsQuery.currentData || [];
  const supervisors = supervisorsQuery.currentData || [];
  const displayedError = error || (role === "supervisor" && (statesQuery.error?.message || districtsQuery.error?.message || supervisorsQuery.error?.message));

  const resetCredentials = () => {
    setEmail("");
    setPassword("");
    setError("");
  };

  const selectRole = (nextRole) => {
    setRole(nextRole);
  };

  useEffect(() => {
    if (session?.role === "super" && session?.adminId) {
      navigate("/nohm-dashboard", { replace: true });
      return;
    }
    if (session?.role === "supervisor" && session?.supId) {
      navigate("/supervisor-dashboard", { replace: true });
      return;
    }
    if (session?.role === "state" && session?.adminId) {
      navigate("/state-dashboard", { replace: true });
      return;
    }
    if (session?.role === "district" && session?.adminId) navigate("/district-dashboard", { replace: true });
  }, [navigate, session.role, session.supId, session.adminId]);

  useEffect(() => {
    resetCredentials();
  }, [role, ministry]);

  const selectState = (stateCode) => {
    setLocation({ stateCode, districtCode: "", person: "" });
    resetCredentials();
  };

  const selectDistrict = (districtCode) => {
    setLocation((current) => ({ ...current, districtCode, person: "" }));
    resetCredentials();
  };

  const selectSupervisor = (person) => {
    setLocation((current) => ({ ...current, person }));
    setEmail("");
    setPassword("");
    setError("");
  };

  const signInSupervisor = async () => {
    if (!location.stateCode || !location.districtCode || !location.person) throw new Error("Please choose your state, district and name.");
    if (!email.trim() || !password) throw new Error("Please enter both your e-mail and password.");
    const response = await apiPost("/api/supervisors/login", { email: email.trim(), password });
    const supervisor = response.supervisor;
    const cohvType = supervisor.cohv_type || (supervisor.department_name ? supervisor.department_name.replace(/ Department$/i, "") : "Public Health");
    setSession({
      role: "supervisor",
      roleName: "COHV Supervisor",
      user: supervisor.email,
      supId: supervisor.supervisor_code,
      title: supervisor.designation ? `${supervisor.supervisor_name} · ${supervisor.designation}` : supervisor.supervisor_name,
      name: supervisor.supervisor_name,
      pillarLabel: supervisor.department_name || supervisor.cohv_type || "Public Health Department",
      cohvType: cohvType,
      state: supervisor.state_name,
      district: supervisor.district_name,
      block: supervisor.block_name,
      token: response.access_token,
      expiresIn: response.expires_in,
    });
    navigate("/supervisor-dashboard");
  };

  const submit = async (event) => {
    event.preventDefault();
    if (busy) return;
    setError("");
    setBusy(true);
    try {
      if (!role) throw new Error("Please choose your access level.");
      if (role === "supervisor") {
        await signInSupervisor();
        return;
      }
      if (role === "district") {
        if (!email.trim() || !password) throw new Error("Please enter your username and password.");
        const response = await apiPost("/api/auth/district/login", { username: email.trim(), password });
        const account = response.district;
        setSession({
          role: "district", roleName: "District Nodal Officer", adminId: account.admin_id,
          roleId: account.role_id, user: account.email, name: account.account_name,
          title: account.account_name, state: account.state_name, district: account.district_name,
          stateLgdCode: account.state_lgd_code, districtLgdCode: account.district_lgd_code,
          token: response.access_token, expiresIn: response.expires_in,
        });
        navigate("/district-dashboard");
        return;
      }
      if (role === "state") {
        if (!email.trim() || !password) throw new Error("Please enter your username and password.");
        const response = await apiPost("/api/auth/state/login", { username: email.trim(), password });
        const account = response.state;
        setSession({
          role: "state", roleName: "State Nodal Officer", adminId: account.admin_id,
          roleId: account.role_id, user: account.email, name: account.account_name,
          title: account.account_name, state: account.state_name, stateLgdCode: account.state_lgd_code,
          token: response.access_token, expiresIn: response.expires_in,
        });
        navigate("/state-dashboard");
        return;
      }
      if (role === "super") {
        if (!email.trim() || !password) throw new Error("Please enter your username and password.");
        const response = await apiPost("/api/auth/nohm/login", { username: email.trim(), password });
        const account = response.nohm;
        setSession({
          role: "super", roleName: "NOHM / NCDC", adminId: account.admin_id,
          roleId: account.role_id, user: account.email, name: account.account_name,
          title: account.account_name, token: response.access_token, expiresIn: response.expires_in,
        });
        navigate("/nohm-dashboard");
        return;
      }
      const account = DEMO_ACCOUNTS[email.trim().toLowerCase()];
      if (!email.trim() || !password) throw new Error("Please enter both your login ID and password.");
      if (!account || account.password !== password) throw new Error("The login ID or password is incorrect.");
      if (account.role !== role) throw new Error(`This account belongs to ${ROLE_NAMES[account.role]}. Please choose that access level above.`);
      if (role === "ministry" && (!ministry || ministry !== account.ministry)) throw new Error(ministry ? "The selected department does not match this account." : "Please select your department.");
      window.setTimeout(() => {
        setBusy(false);
        toast(`${ROLE_NAMES[role]} dashboard is not part of this build yet.`);
      }, 600);
    } catch (reason) {
      setBusy(false);
      setError(reason.detail || reason.message || "Sign in failed.");
    }
  };

  return (
    <>
      <ShellTop mode="login" />
      <main className="flex-1 grid grid-cols-1 lg:grid-cols-[minmax(0,1.25fr)_minmax(420px,1fr)] w-full min-h-[calc(100vh-160px)] bg-white" id="main">
        <aside className="relative overflow-hidden min-h-[220px] lg:min-h-[540px] w-full bg-slate-200" aria-label="About One Health">
          <img className="absolute inset-0 w-full h-full object-cover object-center" src="/assets/img/india-milking.jpg" alt="One Health India" />
        </aside>
        <section className="bg-white border-t lg:border-t-0 lg:border-l border-slate-200 flex flex-col items-center justify-center p-6 md:p-10">
          <div className="w-full max-w-[430px] my-auto py-2">
            <h2 className="text-2xl font-extrabold text-slate-900 tracking-tight mb-1">
              Sign in
            </h2>
            <p className="text-sm text-slate-500 mb-4">
              Choose your access level to continue.
            </p>
            <RoleSelector selectedRole={role} onChange={selectRole} />
            <form onSubmit={submit} noValidate autoComplete="off">
              {role === "ministry" && <MinistrySelector ministry={ministry} onChange={setMinistry} />}
              {role === "supervisor" && (
                <SupervisorPosting
                  location={location}
                  options={{ states, districts, supervisors }}
                  onState={selectState}
                  onDistrict={selectDistrict}
                  onPerson={selectSupervisor}
                />
              )}
              <CredentialsFields
                role={role}
                email={email}
                password={password}
                showPassword={showPassword}
                onEmailChange={(event) => {
                  setEmail(event.target.value);
                  setError("");
                }}
                onPasswordChange={(event) => {
                  setPassword(event.target.value);
                  setError("");
                }}
                onTogglePassword={() => setShowPassword((current) => !current)}
              />
              <div className="flex items-center justify-between text-xs text-slate-600 my-3">
                <label className="inline-flex items-center gap-2 cursor-pointer">
                  <input type="checkbox" className="accent-[#802b48]" /> Remember me
                </label>
                <a
                  href="/forgot-password"
                  className="text-[#802b48] font-semibold hover:underline no-underline"
                  onClick={(event) => {
                    event.preventDefault();
                    navigate("/forgot-password");
                  }}
                >
                  Forgot password?
                </a>
              </div>
              {displayedError && (
                <div className="flex items-center gap-2 p-2.5 rounded-md bg-red-50 border border-red-200 text-red-800 text-xs font-semibold mb-3" role="alert">
                  <Icon name="alert" className="w-4 h-4 shrink-0 text-red-600" />
                  <span>{displayedError}</span>
                </div>
              )}
              <button
                type="submit"
                className="w-full h-11 bg-[#802b48] hover:bg-[#6d243d] text-white text-sm font-semibold rounded-md flex items-center justify-center gap-2 cursor-pointer border-0 shadow-xs transition-all hover:shadow-sm disabled:opacity-75 disabled:pointer-events-none group"
                aria-busy={busy}
              >
                {busy ? (
                  <>
                    <span className="w-4 h-4 rounded-full border-2 border-white/40 border-t-white animate-spin" aria-hidden="true" />
                    Signing in…
                  </>
                ) : (
                  <>
                    <span>{role ? `Sign in as ${ROLE_NAMES[role]}` : "Sign in"}</span>
                    <Icon name="arrow" className="w-4 h-4 shrink-0 !stroke-white group-hover:translate-x-1 transition-transform" />
                  </>
                )}
              </button>
            </form>
            <p className="text-center text-xs mt-4">
              <Link to="/super-admin/login" className="text-[#802b48] font-semibold hover:underline">
                Super Admin sign in
              </Link>
            </p>
            <p className="text-center text-xs text-slate-500 mt-4">
              Not a registered user?{" "}
              <a
                href="#"
                className="text-[#802b48] font-semibold hover:underline no-underline"
                onClick={(event) => {
                  event.preventDefault();
                  toast("Public portal is not part of this build.");
                }}
              >
                Back to public portal
              </a>
            </p>
          </div>
        </section>
      </main>
      <ShellBottom mode="login" />
    </>
  );
}
