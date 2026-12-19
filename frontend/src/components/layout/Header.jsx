import { useEffect, useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { Icon } from "../../lib/icons.jsx";
import { useToast } from "../../shell/ToastContext.jsx";
import { clearSession } from "../../lib/session.js";
import { useSelector } from "react-redux";
import { selectSession } from "../../store/authSlice.js";
import { apiAuthPost } from "../../lib/api.js";

function GovStrip() {
  const toast = useToast();
  const [fs, setFs] = useState("");

  useEffect(() => {
    try {
      const saved = localStorage.getItem("oh_fs") || "";
      if (saved) document.documentElement.classList.add(`fs-${saved}`);
      setFs(saved);
    } catch {
      // Local storage is optional.
    }
  }, []);

  const pickSize = (size) => {
    document.documentElement.classList.remove("fs-sm", "fs-lg");
    if (size) document.documentElement.classList.add(`fs-${size}`);
    try {
      localStorage.setItem("oh_fs", size);
    } catch {
      // Local storage is optional.
    }
    setFs(size);
  };

  return (
    <div className="bg-[#0b1626] text-slate-200 text-xs py-1.5 px-4 md:px-8 border-b border-slate-800">
      <div className="w-full flex items-center justify-between gap-4">
        <div className="flex items-center gap-2.5">
          <img className="h-5 w-auto" src="/assets/img/emblem-white.png" alt="Emblem of India" />
          {/* <span className="font-['Noto_Sans_Devanagari']">भारत सरकार</span> */}
          {/* <span className="w-px h-3.5 bg-white/30 hidden sm:block" aria-hidden="true" /> */}
          <b className="font-semibold text-white">Government of India</b>
        </div>
        <div className="flex items-center gap-2 text-xs">
          <a className="hidden md:inline text-slate-300 hover:text-white transition-colors" href="#main">
            Skip to main content
          </a>
          <span className="w-px h-3.5 bg-white/20 hidden md:block" aria-hidden="true" />
          <span className="flex items-center gap-0.5" role="group" aria-label="Text size">
            <button
              className={`px-1.5 py-0.5 rounded font-semibold cursor-pointer border-0 ${
                fs === "sm" ? "bg-white/20 text-white" : "text-slate-300 hover:text-white bg-transparent"
              }`}
              aria-pressed={fs === "sm"}
              aria-label="Smaller text"
              onClick={() => pickSize("sm")}
            >
              A-
            </button>
            <button
              className={`px-1.5 py-0.5 rounded font-semibold cursor-pointer border-0 ${
                fs === "" ? "bg-white/20 text-white" : "text-slate-300 hover:text-white bg-transparent"
              }`}
              aria-pressed={fs === ""}
              aria-label="Normal text"
              onClick={() => pickSize("")}>
              A
            </button>
            <button
              className={`px-1.5 py-0.5 rounded font-semibold cursor-pointer border-0 ${
                fs === "lg" ? "bg-white/20 text-white" : "text-slate-300 hover:text-white bg-transparent"
              }`}
              aria-pressed={fs === "lg"}
              aria-label="Larger text"
              onClick={() => pickSize("lg")}>
              A+
            </button>
          </span>
          <span className="w-px h-3.5 bg-white/20" aria-hidden="true" />
          <span className="flex items-center gap-1" role="group" aria-label="Language">
            <button className="px-1.5 py-0.5 rounded font-bold text-white bg-transparent border-0 cursor-pointer" aria-pressed="true">
              English
            </button>
            {/* <button
              className="px-1.5 py-0.5 rounded font-['Noto_Sans_Devanagari'] text-slate-300 hover:text-white bg-transparent border-0 cursor-pointer"
              aria-pressed="false"
              onClick={() => toast("हिन्दी संस्करण — preview only")}
            >
              हिन्दी
            </button> */}
          </span>
        </div>
      </div>
    </div>
  );
}

const SUP_TABS = [
  { key: "sup-dashboard", label: "Dashboard", to: "/supervisor-dashboard" },
  { key: "sup-approvals", label: "Approvals", to: "/supervisor-approvals" },
  { key: "sup-reports", label: "Reports", to: "/supervisor-reports" },
  { key: "resources", label: "Resources", to: "/supervisor-resources" },
];

const DISTRICT_TABS = [
  { key: "district-dashboard", label: "Dashboard", to: "/district-dashboard" },
  { key: "district-team", label: "Supervisors & COHVs", to: "/district-team" },
  { key: "district-approvals", label: "Approvals", to: "/district-approvals" },
  { key: "district-reports", label: "Reports", to: "/district-reports" },
  { key: "resources", label: "Resources", to: "/district-resources" },
];

const STATE_TABS = [
  { key: "state-dashboard", label: "Dashboard", to: "/state-dashboard" },
  { key: "state-team", label: "Supervisors & COHVs", to: "/state-team" },
  { key: "state-approvals", label: "Approvals", to: "/state-approvals" },
  { key: "state-reports", label: "Reports", to: "/state-reports" },
  { key: "resources", label: "Resources", to: "/state-resources" },
];

const NOHM_TABS = STATE_TABS.map((tab) => ({
  ...tab, key: tab.key.replace("state-", "nohm-"), to: tab.to.replace("/state-", "/nohm-"),
}));

export default function Header({ mode, active }) {
  const toast = useToast();
  const navigate = useNavigate();
  const [open, setOpen] = useState(false);
  const login = mode === "login";
  const currentSession = useSelector(selectSession);
  const session = login ? {} : currentSession;
  const district = mode === "district";
  const state = mode === "state";
  const nohm = mode === "nohm";
  const tabs = nohm ? NOHM_TABS : state ? STATE_TABS : district ? DISTRICT_TABS : SUP_TABS;
  const home = nohm ? "/nohm-dashboard" : state ? "/state-dashboard" : district ? "/district-dashboard" : "/supervisor-dashboard";

  const signOut = async (event) => {
    event?.preventDefault();
    if (district || state || nohm) {
      try { await apiAuthPost(`/api/auth/${mode}/logout`); }
      catch (error) {
        if (![401, 403].includes(error.status)) { toast("Could not sign out. Please try again."); return; }
      }
    }
    clearSession();
    navigate("/", { replace: true });
  };

  return (
    <>
      <GovStrip />
      <header className="bg-white border-b border-[#e2dad5] py-3.5 px-4 md:px-8">
        <div className="w-full flex items-center justify-between gap-5">
          {!login && (
            <button
              className="lg:hidden w-9.5 h-9.5 rounded-md border border-[#e2dad5] bg-white text-slate-600 flex items-center justify-center cursor-pointer shrink-0"
              aria-label="Open menu"
              aria-expanded={open}
              onClick={() => setOpen((value) => !value)}
            >
              <Icon name={open ? "x" : "menu"} />
            </button>
          )}
          <div className="flex items-center gap-3 min-w-0">
            <Link
              className="brand-link flex items-center gap-3 text-slate-900 !no-underline hover:!no-underline focus:!no-underline group"
              style={{ textDecoration: "none" }}
              to={login ? "/" : home}
              aria-label="One Health — Home"
            >
              <img
                className="w-12 h-12 shrink-0 object-contain drop-shadow-xs group-hover:scale-105 transition-transform"
                src="/assets/logos/logo.png"
                alt="SETU"
              />
              <span className="!no-underline" style={{ textDecoration: "none" }}>
                <b className="block font-extrabold text-base md:text-lg text-slate-900 tracking-wide leading-tight !no-underline" style={{ textDecoration: "none" }}>
                  SETU
                </b>
                <small className="block text-xs text-slate-500 mt-0.5 !no-underline" style={{ textDecoration: "none" }}>
                  Bridging the Silos
                </small>
              </span>
            </Link>
          </div>
          <div className="flex items-center gap-3 ml-auto">
            <div className="hidden lg:flex items-center gap-3 pr-2 border-r border-[#e2dad5]">
              <img
                className="w-auto object-contain"
                style={{ height: "38px", maxHeight: "38px" }}
                src="/assets/img/emblem.png"
                alt="Government of India"
              />
              <img
                className="w-auto object-contain"
                style={{ height: "38px", maxHeight: "38px" }}
                src="/assets/img/ncdc.png"
                alt="National Centre for Disease Control"
              />
            </div>
            {login ? (
              <Link
                className="inline-flex items-center gap-2 px-3.5 py-2 rounded-md border border-[#d1d5db] bg-white text-slate-800 text-xs font-semibold hover:bg-slate-50 hover:border-slate-400 transition-all no-underline"
                to="/"
              >
                <Icon name="back" className="w-4 h-4 text-slate-600" />
                Public portal
              </Link>
            ) : (
              <div className="flex items-center gap-2.5">
                <span className="w-9 h-9 rounded-full bg-[#b85c78] text-white flex items-center justify-center font-bold text-xs shrink-0 shadow-xs" aria-hidden="true">
                  {nohm ? "NH" : state ? "SN" : district ? "DN" : "SV"}
                </span>
                <div className="hidden sm:block text-left leading-tight">
                  <b className="block text-xs font-bold text-slate-900 leading-tight">{nohm ? "NOHM / NCDC" : state ? "State Nodal Officer" : district ? "District Nodal Officer" : "COHV Supervisor"}</b>
                  <small className="block text-[11px] text-slate-500">{session.title || "Supervisor"}</small>
                </div>
                <Link
                  className="w-9 h-9 rounded-md border border-[#e2dad5] hover:border-slate-400 bg-white text-slate-600 hover:text-slate-900 flex items-center justify-center transition-all cursor-pointer no-underline shrink-0"
                  to="/"
                  id="logout"
                  aria-label="Sign out"
                  title="Sign out"
                  onClick={signOut}
                >
                  <Icon name="logout" />
                </Link>
              </div>
            )}
          </div>
        </div>
      </header>
      {login ? (
        <div className="h-1 bg-[#802b48] w-full" aria-hidden="true" />
      ) : (
        <nav className={`bg-[#b85c78] px-4 md:px-8 shadow-xs ${open ? "block" : "hidden lg:block"}`} aria-label="Main">
          <div className="w-full flex items-center">
            <div className="flex flex-col lg:flex-row items-stretch lg:items-center gap-1 w-full py-1">
              {tabs.map((tab) =>
                tab.to ? (
                  <Link
                    key={tab.key}
                    to={tab.to}
                    className={`inline-flex items-center gap-2 h-11 px-4 text-sm font-medium rounded-md transition-colors whitespace-nowrap no-underline cursor-pointer ${
                      tab.key === active
                        ? "bg-[#8a3f57] !text-white font-bold shadow-inner"
                        : "text-white hover:bg-black/10"
                    }`}
                    aria-current={tab.key === active ? "page" : undefined}
                  >
                    {tab.label}
                  </Link>
                ) : (
                  <a
                    key={tab.key}
                    href="#"
                    className="inline-flex items-center gap-2 h-11 px-4 text-white text-sm font-medium rounded-md hover:bg-black/10 transition-colors whitespace-nowrap no-underline cursor-pointer"
                    onClick={(event) => {
                      event.preventDefault();
                      toast(`${tab.label} — next screen`);
                    }}
                  >
                    {tab.label}
                  </a>
                )
              )}
              <a
                className="lg:hidden inline-flex items-center gap-2 h-11 px-4 text-white text-sm font-medium rounded-md hover:bg-black/10 transition-colors whitespace-nowrap no-underline cursor-pointer"
                href="#"
                onClick={(event) => {
                  event.preventDefault();
                  signOut(event);
                }}
              >
                Sign out
              </a>
            </div>
          </div>
        </nav>
      )}
    </>
  );
}
