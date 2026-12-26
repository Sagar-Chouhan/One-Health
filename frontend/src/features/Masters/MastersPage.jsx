import { useCallback, useEffect, useState } from "react";
import { Link, useNavigate, useSearchParams } from "react-router-dom";
import { ShellBottom, ShellTop } from "@/shell/Shell.jsx";
import { masterRequest, readMasterToken, storeMasterToken } from "./api.js";
import { buttonStyle, inputStyle } from "./fields.js";
import MasterTable from "./MasterTable.jsx";

const loginPath = "/super-admin/login";

export default function MastersPage() {
  const navigate = useNavigate();
  const [params] = useSearchParams();
  const table = params.get("table") || "";
  const [revision, setRevision] = useState(0);
  const [access, setAccess] = useState(null);
  const [loadError, setLoadError] = useState("");
  const [logoutError, setLogoutError] = useState("");
  const [signingOut, setSigningOut] = useState(false);

  const signIn = useCallback(() => {
    storeMasterToken(null);
    navigate(loginPath, { replace: true });
  }, [navigate]);

  const handleAccessError = useCallback((error) => {
    if (error.status === 401 || error.status === 403) {
      signIn();
      return true;
    }
    return false;
  }, [signIn]);

  useEffect(() => {
    if (!readMasterToken()) {
      signIn();
      return;
    }
    const controller = new AbortController();
    setLoadError("");
    masterRequest("/workspace", {
      signal: controller.signal,
      params: new URLSearchParams({ table }),
    })
      .then((workspace) => {
        if (!controller.signal.aborted) setAccess({ ...workspace, table });
      })
      .catch((error) => {
        if (!controller.signal.aborted && !handleAccessError(error)) setLoadError(error.message);
      });
    return () => controller.abort();
  }, [table, revision, handleAccessError, signIn]);

  async function logout() {
    setSigningOut(true);
    setLogoutError("");
    try {
      await masterRequest("/session/logout", { method: "POST" });
      signIn();
    } catch (error) {
      if (!handleAccessError(error)) setLogoutError(error.message);
    } finally {
      setSigningOut(false);
    }
  }

  function refreshCatalog() {
    setRevision((value) => value + 1);
  }

  const selected = access?.table === table ? access.selected : null;
  const activeName = selected?.name || table;

  return (
    <>
      <ShellTop mode="login" />
      <main id="main" className="flex-1 bg-[#f5f1ee] px-4 py-5 sm:px-6 sm:py-7 lg:px-8">
        {access ? (
          <div className="mx-auto max-w-[90rem]">
            <header className="mb-5 flex flex-wrap items-center justify-between gap-x-4 gap-y-3 border-b border-slate-300/70 pb-4">
              <div className="min-w-0">
                <h1 className="text-xl font-bold tracking-tight text-slate-900 sm:text-2xl">Master Data Management</h1>
                <p className="mt-1 text-sm text-slate-600">{access.admin.account_name} · {access.admin.role_name}</p>
              </div>
              <button type="button" onClick={logout} disabled={signingOut} className={buttonStyle}>
                {signingOut ? "Signing out…" : "Sign out"}
              </button>
            </header>
            {logoutError && <p role="alert" className="mb-4 text-sm text-red-800">{logoutError}</p>}
            <div className="grid items-start gap-4 lg:grid-cols-[228px_minmax(0,1fr)] lg:gap-6">
              <label className="grid gap-1.5 text-sm font-semibold text-slate-800 lg:hidden">
                Masters
                <select
                  className={`${inputStyle} w-full min-w-0`}
                  value={activeName}
                  onChange={(event) => navigate(`?table=${event.target.value}`)}
                >
                  {access.catalog.map(({ name, label }) => <option key={name} value={name}>{label}</option>)}
                </select>
              </label>
              <aside className="sticky top-4 hidden overflow-hidden rounded-xl border border-slate-200 bg-white shadow-sm lg:block">
                <nav aria-label="Masters">
                  <h2 className="border-b border-slate-100 px-4 py-3 text-sm font-bold text-slate-900">Masters</h2>
                  <ul className="max-h-[calc(100dvh-6rem)] space-y-0.5 overflow-y-auto p-2 [scrollbar-color:#cbd5e1_transparent] [scrollbar-width:thin]">
                    {access.catalog.map((master) => {
                      const active = master.name === activeName;
                      return (
                        <li key={master.name}>
                          <Link
                            to={`?table=${master.name}`}
                            aria-current={active ? "page" : undefined}
                            className={`block rounded-md border-l-2 px-3 py-2 text-sm leading-5 no-underline focus-visible:outline focus-visible:outline-2 focus-visible:-outline-offset-2 focus-visible:outline-[#802b48] ${active ? "border-[#802b48] bg-[#f6eaf0] font-semibold text-[#802b48]" : "border-transparent text-slate-700 hover:bg-slate-50 hover:text-slate-900"}`}
                          >
                            {master.label}
                          </Link>
                        </li>
                      );
                    })}
                  </ul>
                </nav>
              </aside>
              {loadError ? (
                <p role="alert" className="text-red-800">{loadError}</p>
              ) : !selected ? (
                <p role="status" className="p-4 text-slate-600">Loading table...</p>
              ) : (
                <MasterTable key={selected.name} master={selected} onAccessError={handleAccessError} onCatalogChange={refreshCatalog} />
              )}
            </div>
          </div>
        ) : loadError ? (
          <div className="mx-auto max-w-xl rounded-lg border border-red-200 bg-white p-4">
            <p role="alert" className="text-sm text-red-800">{loadError}</p>
            <Link to={loginPath} className="mt-3 inline-block text-sm font-semibold text-[#802b48]">Back to sign in</Link>
          </div>
        ) : (
          <div role="status" className="mx-auto max-w-[90rem]">
            <h1 className="text-xl font-bold text-slate-900 sm:text-2xl">Master Data Management</h1>
            <p className="mt-1 text-sm text-slate-600">Loading masters...</p>
            <div aria-hidden="true" className="mt-5 grid gap-6 motion-safe:animate-pulse lg:grid-cols-[228px_1fr]">
              <div className="h-12 rounded-lg bg-white lg:h-80" />
              <div className="h-80 rounded-lg bg-white p-5">
                {[1, 2, 3, 4, 5, 6].map((row) => <div key={row} className="mb-5 h-6 rounded bg-slate-100" />)}
              </div>
            </div>
          </div>
        )}
      </main>
      <ShellBottom mode="login" />
    </>
  );
}
