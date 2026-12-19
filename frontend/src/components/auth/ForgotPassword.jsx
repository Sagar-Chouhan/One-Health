import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { apiPost } from "../../lib/api.js";
import { Icon } from "../../lib/icons.jsx";
import { ShellBottom, ShellTop } from "../../shell/Shell.jsx";

export default function ForgotPassword() {
  const navigate = useNavigate();
  const [login, setLogin] = useState("");
  const [busy, setBusy] = useState(false);
  const [sent, setSent] = useState(false);
  const [error, setError] = useState("");

  const submit = async (event) => {
    event.preventDefault();
    if (busy) return;
    setError("");
    if (!login.trim()) {
      setError("Please enter your e-mail, Volunteer ID or mobile number.");
      return;
    }
    setBusy(true);
    try {
      const res = await apiPost("/api/auth/request-pin-reset", { login: login.trim() });
      setSent(true);
      if (res?.message) setError("");
    } catch (reason) {
      setError(reason.detail || reason.message || "Could not send the reset link. Please try again.");
    } finally {
      setBusy(false);
    }
  };

  return (
    <>
      <ShellTop mode="login" />
      <main className="flex-1 flex items-center justify-center w-full min-h-[calc(100vh-160px)] bg-white p-6" id="main">
        <div className="w-full max-w-[430px]">
          <button
            type="button"
            onClick={() => navigate("/")}
            className="mb-4 inline-flex items-center gap-1.5 text-xs font-semibold text-slate-500 hover:text-[#802b48] bg-transparent border-0 cursor-pointer"
          >
            <Icon name="arrow" className="w-4 h-4 rotate-180" /> Back to sign in
          </button>

          <h2 className="text-2xl font-extrabold text-slate-900 tracking-tight mb-1">Forgot your PIN?</h2>
          <p className="text-sm text-slate-500 mb-5">
            Enter your registered e-mail, Volunteer ID or mobile number and we'll send a reset link to your e-mail.
          </p>

          {sent ? (
            <div className="flex flex-col gap-3">
              <div className="flex items-start gap-2 p-3 rounded-md bg-emerald-50 border border-emerald-200 text-emerald-800 text-sm">
                <Icon name="check" className="w-5 h-5 shrink-0 text-emerald-600" />
                <span>
                  If an account exists, a reset link has been sent to the registered e-mail. Please check your
                  inbox (and spam) and open the link to set a new PIN. The link is valid for 30 minutes.
                </span>
              </div>
              <button
                type="button"
                onClick={() => navigate("/")}
                className="w-full h-11 bg-[#802b48] hover:bg-[#6d243d] text-white text-sm font-semibold rounded-md cursor-pointer border-0 shadow-xs"
              >
                Back to sign in
              </button>
            </div>
          ) : (
            <form onSubmit={submit} noValidate>
              <div className="mb-3 text-left">
                <label htmlFor="login" className="block text-xs font-semibold text-slate-700 mb-1">
                  E-mail / Volunteer ID / Mobile
                </label>
                <div className="relative">
                  <Icon name="mail" className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-slate-400 pointer-events-none" />
                  <input
                    id="login"
                    name="login"
                    className="w-full h-10 px-3 pl-10 rounded-md border border-slate-300 bg-white text-slate-900 text-sm focus:outline-none focus:border-[#802b48] focus:ring-2 focus:ring-[#802b48]/20 transition-all placeholder:text-slate-400"
                    type="text"
                    placeholder="volunteer@example.com"
                    autoComplete="off"
                    autoCapitalize="none"
                    spellCheck="false"
                    value={login}
                    onChange={(e) => {
                      setLogin(e.target.value);
                      setError("");
                    }}
                  />
                </div>
              </div>

              {error && (
                <div className="flex items-center gap-2 p-2.5 rounded-md bg-red-50 border border-red-200 text-red-800 text-xs font-semibold mb-3" role="alert">
                  <Icon name="alert" className="w-4 h-4 shrink-0 text-red-600" />
                  <span>{error}</span>
                </div>
              )}

              <button
                type="submit"
                disabled={busy}
                className="w-full h-11 bg-[#802b48] hover:bg-[#6d243d] text-white text-sm font-semibold rounded-md flex items-center justify-center gap-2 cursor-pointer border-0 shadow-xs transition-all disabled:opacity-75 disabled:pointer-events-none"
                aria-busy={busy}
              >
                {busy ? (
                  <>
                    <span className="w-4 h-4 rounded-full border-2 border-white/40 border-t-white animate-spin" aria-hidden="true" />
                    Sending…
                  </>
                ) : (
                  "Send reset link"
                )}
              </button>
            </form>
          )}
        </div>
      </main>
      <ShellBottom mode="login" />
    </>
  );
}
