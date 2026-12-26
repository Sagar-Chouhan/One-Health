import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { useSelector } from "react-redux";
import { apiPost } from "../../lib/api.js";
import { Icon } from "../../lib/icons.jsx";
import { clearSession, setSession } from "../../lib/session.js";
import { storeMasterToken } from "../../features/Masters/api.js";
import { selectSession } from "../../store/authSlice.js";
import { ShellBottom, ShellTop } from "../../shell/Shell.jsx";
import { useToast } from "../../shell/ToastContext.jsx";

function establishSession(response) {
  if (response.role === "super_admin") {
    clearSession();
    storeMasterToken(response.access_token);
    return response.redirect || "/super-admin/masters";
  }

  storeMasterToken(null);

  if (response.role === "supervisor") {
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
      cohvType,
      state: supervisor.state_name,
      district: supervisor.district_name,
      block: supervisor.block_name,
      token: response.access_token,
      expiresIn: response.expires_in,
    });
    return response.redirect || "/supervisor-dashboard";
  }

  if (response.role === "district") {
    const account = response.district;
    setSession({
      role: "district",
      roleName: "District Nodal Officer",
      adminId: account.admin_id,
      roleId: account.role_id,
      user: account.email,
      name: account.account_name,
      title: account.account_name,
      state: account.state_name,
      district: account.district_name,
      stateLgdCode: account.state_lgd_code,
      districtLgdCode: account.district_lgd_code,
      token: response.access_token,
      expiresIn: response.expires_in,
    });
    return response.redirect || "/district-dashboard";
  }

  if (response.role === "state") {
    const account = response.state;
    setSession({
      role: "state",
      roleName: "State Nodal Officer",
      adminId: account.admin_id,
      roleId: account.role_id,
      user: account.email,
      name: account.account_name,
      title: account.account_name,
      state: account.state_name,
      stateLgdCode: account.state_lgd_code,
      token: response.access_token,
      expiresIn: response.expires_in,
    });
    return response.redirect || "/state-dashboard";
  }

  if (response.role === "super") {
    const account = response.nohm;
    setSession({
      role: "super",
      roleName: "NOHM / NCDC",
      adminId: account.admin_id,
      roleId: account.role_id,
      user: account.email,
      name: account.account_name,
      title: account.account_name,
      token: response.access_token,
      expiresIn: response.expires_in,
    });
    return response.redirect || "/nohm-dashboard";
  }

  throw new Error("Unsupported account role.");
}

export default function Login() {
  const navigate = useNavigate();
  const toast = useToast();
  const session = useSelector(selectSession);
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [showPassword, setShowPassword] = useState(false);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");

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
    if (session?.role === "district" && session?.adminId) {
      navigate("/district-dashboard", { replace: true });
    }
  }, [navigate, session.role, session.supId, session.adminId]);

  const submit = async (event) => {
    event.preventDefault();
    if (busy) return;
    setError("");
    const trimmedEmail = email.trim();
    if (!trimmedEmail || !password) {
      setError("Please enter both your email and password.");
      return;
    }
    setBusy(true);
    try {
      const response = await apiPost("/api/auth/unified-login", {
        email: trimmedEmail,
        password,
      });
      const target = establishSession(response);
      navigate(target, { replace: true });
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
            <p className="text-sm text-slate-500 mb-6">
              Enter your email and password to continue.
            </p>
            <form onSubmit={submit} noValidate autoComplete="off">
              <div className="mb-3 text-left">
                <label htmlFor="email" className="block text-xs font-semibold text-slate-700 mb-1">
                  Email
                </label>
                <div className="relative">
                  <Icon name="mail" className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-slate-400 pointer-events-none" />
                  <input
                    id="email"
                    name="email"
                    className="w-full h-10 px-3 pl-10 rounded-md border border-slate-300 bg-white text-slate-900 text-sm focus:outline-none focus:border-[#802b48] focus:ring-2 focus:ring-[#802b48]/20 transition-all placeholder:text-slate-400"
                    type="text"
                    placeholder="name@onehealth.in"
                    autoComplete="username"
                    autoCorrect="off"
                    autoCapitalize="none"
                    spellCheck="false"
                    value={email}
                    onChange={(event) => {
                      setEmail(event.target.value);
                      setError("");
                    }}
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
                    autoComplete="current-password"
                    value={password}
                    onChange={(event) => {
                      setPassword(event.target.value);
                      setError("");
                    }}
                  />
                  <button
                    type="button"
                    className="absolute right-1.5 top-1/2 -translate-y-1/2 w-8 h-8 rounded flex items-center justify-center text-slate-400 hover:text-slate-700 bg-transparent border-0 cursor-pointer transition-colors"
                    aria-label={showPassword ? "Hide password" : "Show password"}
                    aria-pressed={showPassword}
                    onClick={() => setShowPassword((current) => !current)}
                  >
                    <Icon name={showPassword ? "eye-off" : "eye"} className="w-4.5 h-4.5" />
                  </button>
                </div>
              </div>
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
              {error && (
                <div className="flex items-center gap-2 p-2.5 rounded-md bg-red-50 border border-red-200 text-red-800 text-xs font-semibold mb-3" role="alert">
                  <Icon name="alert" className="w-4 h-4 shrink-0 text-red-600" />
                  <span>{error}</span>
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
                    <span>Sign in</span>
                    <Icon name="arrow" className="w-4 h-4 shrink-0 !stroke-white group-hover:translate-x-1 transition-transform" />
                  </>
                )}
              </button>
            </form>
            <p className="text-center text-xs text-slate-500 mt-5">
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
