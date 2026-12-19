import { useState } from "react";
import { useNavigate, useSearchParams } from "react-router-dom";
import { apiPost } from "../../lib/api.js";
import { Icon } from "../../lib/icons.jsx";
import { ShellBottom, ShellTop } from "../../shell/Shell.jsx";

function PinField({ id, label, value, onChange, show, onToggle, placeholder }) {
  return (
    <div className="mb-3 text-left">
      <label htmlFor={id} className="block text-xs font-semibold text-slate-700 mb-1">{label}</label>
      <div className="relative">
        <Icon name="lock" className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-slate-400 pointer-events-none" />
        <input
          id={id}
          name={id}
          className="w-full h-10 px-3 pl-10 pr-11 rounded-md border border-slate-300 bg-white text-slate-900 text-sm tracking-widest focus:outline-none focus:border-[#802b48] focus:ring-2 focus:ring-[#802b48]/20 transition-all placeholder:text-slate-400 placeholder:tracking-normal"
          type={show ? "text" : "password"}
          inputMode="numeric"
          autoComplete="off"
          maxLength={6}
          placeholder={placeholder}
          value={value}
          onChange={(e) => onChange(e.target.value.replace(/[^0-9]/g, "").slice(0, 6))}
        />
        <button
          type="button"
          className="absolute right-1.5 top-1/2 -translate-y-1/2 w-8 h-8 rounded flex items-center justify-center text-slate-400 hover:text-slate-700 bg-transparent border-0 cursor-pointer"
          aria-label={show ? "Hide PIN" : "Show PIN"}
          onClick={onToggle}
        >
          <Icon name={show ? "eye-off" : "eye"} className="w-4.5 h-4.5" />
        </button>
      </div>
    </div>
  );
}

export default function ResetPassword() {
  const navigate = useNavigate();
  const [params] = useSearchParams();
  const token = params.get("token") || "";
  const email = params.get("email") || "";

  const [newPin, setNewPin] = useState("");
  const [confirmPin, setConfirmPin] = useState("");
  const [showNew, setShowNew] = useState(false);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const [done, setDone] = useState(false);

  const linkValid = Boolean(token && email);

  const submit = async (event) => {
    event.preventDefault();
    if (busy) return;
    setError("");
    if (!/^[0-9]{4,6}$/.test(newPin)) { setError("New PIN must be 4 to 6 digits."); return; }
    if (newPin !== confirmPin) { setError("New PIN and confirm PIN do not match."); return; }
    setBusy(true);
    try {
      await apiPost("/api/auth/reset-pin", {
        email,
        token,
        new_pin: newPin,
        confirm_pin: confirmPin,
      });
      setDone(true);
    } catch (reason) {
      setError(reason.detail || reason.message || "Could not reset your PIN. Please try again.");
    } finally {
      setBusy(false);
    }
  };

  return (
    <>
      <ShellTop mode="login" />
      <main className="flex-1 flex items-center justify-center w-full min-h-[calc(100vh-160px)] bg-white p-6" id="main">
        <div className="w-full max-w-[430px]">
          <h2 className="text-2xl font-extrabold text-slate-900 tracking-tight mb-1">Reset your PIN</h2>
          <p className="text-sm text-slate-500 mb-5">
            {email ? <>For <b className="text-slate-700">{email}</b>. </> : null}
            Choose a new PIN and confirm it.
          </p>

          {!linkValid ? (
            <div className="flex flex-col gap-3">
              <div className="flex items-start gap-2 p-3 rounded-md bg-red-50 border border-red-200 text-red-800 text-sm">
                <Icon name="alert" className="w-5 h-5 shrink-0 text-red-600" />
                <span>This reset link is invalid or incomplete. Please request a new link from the "Forgot password" page.</span>
              </div>
              <button type="button" onClick={() => navigate("/forgot-password")}
                className="w-full h-11 bg-[#802b48] hover:bg-[#6d243d] text-white text-sm font-semibold rounded-md cursor-pointer border-0 shadow-xs">
                Request a new link
              </button>
            </div>
          ) : done ? (
            <div className="flex flex-col gap-3">
              <div className="flex items-start gap-2 p-3 rounded-md bg-emerald-50 border border-emerald-200 text-emerald-800 text-sm">
                <Icon name="check" className="w-5 h-5 shrink-0 text-emerald-600" />
                <span>Your PIN has been reset successfully. Please sign in with your new PIN.</span>
              </div>
              <button type="button" onClick={() => navigate("/")}
                className="w-full h-11 bg-[#802b48] hover:bg-[#6d243d] text-white text-sm font-semibold rounded-md cursor-pointer border-0 shadow-xs">
                Go to sign in
              </button>
            </div>
          ) : (
            <form onSubmit={submit} noValidate>
              <PinField id="new_pin" label="New PIN (4-6 digits)" value={newPin}
                onChange={setNewPin} show={showNew} onToggle={() => setShowNew((s) => !s)} placeholder="New PIN" />
              <PinField id="confirm_pin" label="Confirm new PIN" value={confirmPin}
                onChange={setConfirmPin} show={showNew} onToggle={() => setShowNew((s) => !s)} placeholder="Re-enter new PIN" />

              {error && (
                <div className="flex items-center gap-2 p-2.5 rounded-md bg-red-50 border border-red-200 text-red-800 text-xs font-semibold mb-3" role="alert">
                  <Icon name="alert" className="w-4 h-4 shrink-0 text-red-600" />
                  <span>{error}</span>
                </div>
              )}

              <button type="submit" disabled={busy} aria-busy={busy}
                className="w-full h-11 bg-[#802b48] hover:bg-[#6d243d] text-white text-sm font-semibold rounded-md flex items-center justify-center gap-2 cursor-pointer border-0 shadow-xs transition-all disabled:opacity-75 disabled:pointer-events-none">
                {busy ? (
                  <>
                    <span className="w-4 h-4 rounded-full border-2 border-white/40 border-t-white animate-spin" aria-hidden="true" />
                    Resetting…
                  </>
                ) : "Reset PIN"}
              </button>
            </form>
          )}
        </div>
      </main>
      <ShellBottom mode="login" />
    </>
  );
}
