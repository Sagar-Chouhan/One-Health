import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { ShellBottom, ShellTop } from "../../shell/Shell.jsx";
import { signInMaster, storeMasterToken } from "./api.js";

const inputStyle = "mt-1 block w-full rounded-md border border-slate-300 bg-white px-3 py-2.5 text-sm";

export default function MasterLogin() {
  const navigate = useNavigate();
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");

  async function submit(event) {
    event.preventDefault();
    const form = new FormData(event.currentTarget);
    setBusy(true);
    setError("");
    try {
      const result = await signInMaster({ email: form.get("email"), password: form.get("password") });
      storeMasterToken(result.access_token);
      navigate("/super-admin/masters", { replace: true });
    } catch (reason) {
      setError(reason.message || "Sign-in failed.");
    } finally {
      setBusy(false);
    }
  }

  return (
    <>
      <ShellTop mode="login" />
      <main id="main" className="flex flex-1 items-center justify-center bg-[#f5f1ee] px-4 py-12">
        <section className="w-full max-w-[430px] rounded-xl border border-slate-200 bg-white p-6 shadow-sm sm:p-8">
          <h1 className="mb-5 text-2xl font-extrabold tracking-tight text-slate-900">Super Admin sign in</h1>
          <form className="space-y-4" onSubmit={submit}>
            <label className="block text-sm font-semibold text-slate-700">
              Email
              <input className={inputStyle} type="email" name="email" required maxLength={254} autoComplete="username" />
            </label>
            <label className="block text-sm font-semibold text-slate-700">
              Password
              <input className={inputStyle} type="password" name="password" required maxLength={256} autoComplete="current-password" />
            </label>
            {error && <p role="alert" className="rounded-md bg-red-50 p-3 text-sm text-red-800">{error}</p>}
            <button type="submit" disabled={busy} className="w-full rounded-md bg-[#802b48] px-4 py-2.5 text-sm font-semibold text-white hover:bg-[#6d243d] disabled:opacity-50">
              {busy ? "Signing in…" : "Sign in"}
            </button>
          </form>
          <Link to="/" className="mt-4 inline-block text-sm font-semibold text-[#802b48] hover:underline">Back to sign in</Link>
        </section>
      </main>
      <ShellBottom mode="login" />
    </>
  );
}
