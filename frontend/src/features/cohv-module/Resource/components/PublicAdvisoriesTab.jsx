import React, { useState } from "react";
import { ADVISORIES_DATA } from "@/features/cohv-module/Resource/services/resource.service.js";

const DISEASE_OPTIONS = [
  { id: "avian", label: "Avian Influenza (H5N1)", dotColor: "bg-amber-500", activeBg: "bg-[#b45309]" },
  { id: "kfd", label: "Kyasanur Forest Disease", dotColor: "bg-orange-600", activeBg: "bg-[#7c2d12]" },
  { id: "bruc", label: "Brucellosis", dotColor: "bg-teal-500", activeBg: "bg-[#0f766e]" },
];

export default function PublicAdvisoriesTab() {
  const [activeDisease, setActiveDisease] = useState("avian");
  const data = ADVISORIES_DATA[activeDisease] || ADVISORIES_DATA.avian;

  return (
    <div className="block animate-fadeIn">
      {/* Disease sub-tabs with Tailwind matching prototype .d-tabs */}
      <div
        className="flex flex-wrap gap-1.5 bg-white p-1 rounded-full border border-[#efe9e5] shadow-xs w-fit mb-3.5"
        role="tablist"
        aria-label="Select disease advisory"
      >
        {DISEASE_OPTIONS.map((d) => {
          const isActive = activeDisease === d.id;
          return (
            <button
              key={d.id}
              type="button"
              role="tab"
              aria-selected={isActive}
              className={`px-3.5 py-1.5 rounded-full text-xs font-bold tracking-wide transition-all inline-flex items-center gap-1.5 cursor-pointer border-0 ${
                isActive
                  ? `${d.activeBg} !text-white shadow-xs`
                  : "text-slate-500 hover:text-slate-900 hover:bg-slate-50"
              }`}
              onClick={() => setActiveDisease(d.id)}
            >
              <span
                className={`w-2 h-2 rounded-full shrink-0 ${d.dotColor}`}
                aria-hidden="true"
              />
              <span className={isActive ? "!text-white font-bold" : ""}>{d.label}</span>
            </button>
          );
        })}
      </div>

      {/* Advisory Hero Card with White Heading matching prototype .adv-hero-mini */}
      <div
        className={`grid grid-cols-1 md:grid-cols-[1fr_auto] gap-4 items-center p-5 md:p-6 rounded-2xl !text-white mb-3.5 shadow-xs transition-all ${
          activeDisease === "avian"
            ? "bg-gradient-to-r from-[#92400e] to-[#b45309]"
            : activeDisease === "kfd"
            ? "bg-gradient-to-r from-[#7c2d12] to-[#9a3412]"
            : "bg-gradient-to-r from-[#115e59] to-[#0f766e]"
        }`}
      >
        <div>
          <span className="inline-block bg-white/20 backdrop-blur-xs !text-white px-2.5 py-1 rounded-full text-[10px] font-extrabold tracking-wider uppercase mb-2">
            {data.badge}
          </span>
          <h2 className="text-lg md:text-xl font-extrabold leading-snug !text-white">
            {data.title}
          </h2>
          <p className="text-xs md:text-sm !text-white/95 mt-1.5 max-w-2xl leading-relaxed">
            {data.description}
          </p>
        </div>
      </div>

      {/* Situation Stat Strip with Tailwind matching prototype .sit-strip */}
      <div className="grid grid-cols-2 md:grid-cols-4 gap-2.5 mb-3.5">
        {data.situationStats.map((stat, idx) => (
          <div
            key={idx}
            className="bg-white border border-[#e2dad5] rounded-xl p-3 md:p-3.5 shadow-xs"
          >
            <div className="text-xl md:text-2xl font-extrabold text-[#1f2a44] leading-none tabular-nums">
              {stat.val}
            </div>
            <div className="text-[10.5px] uppercase tracking-wider text-slate-500 font-bold mt-1.5">
              {stat.lbl}
            </div>
            <div className="text-[11px] text-slate-400 mt-0.5 truncate">{stat.sub}</div>
          </div>
        ))}
      </div>

      {/* About the Disease with Tailwind */}
      <div className="bg-white border border-[#e2dad5] rounded-2xl p-4 md:p-5 mb-3.5 shadow-xs">
        <h3 className="text-sm md:text-base font-extrabold text-slate-900 mb-2">
          About the disease
        </h3>
        <p className="text-xs md:text-sm text-slate-700 leading-relaxed mb-2">
          {data.about.lead}
        </p>
        <p className="text-xs md:text-sm text-slate-700 leading-relaxed">
          <b className="text-slate-900 font-bold">Human symptoms: </b>
          {data.about.symptoms.replace("Human symptoms: ", "")}
        </p>
        {data.about.specialNote && (
          <div className="bg-amber-50 border-l-4 border-amber-500 p-2.5 rounded-r-md mt-2.5 text-xs text-amber-900">
            <b className="font-bold">Early warning signal: </b>
            {data.about.specialNote}
          </div>
        )}
      </div>

      {/* Red Zones with Tailwind */}
      <div className="bg-white border border-[#e2dad5] rounded-2xl p-4 md:p-5 mb-3.5 shadow-xs">
        <h3 className="text-sm md:text-base font-extrabold text-slate-900 mb-2">
          Red zones — where extra caution is needed
        </h3>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-2 mt-2">
          {data.redZones.map((zone, idx) => (
            <div
              key={idx}
              className="grid grid-cols-[auto_1fr] gap-2.5 items-start p-3 rounded-xl border border-[#efe9e5] bg-white"
            >
              <div>
                <span
                  className={`text-[10px] font-extrabold tracking-wider uppercase px-2 py-0.5 rounded !text-white ${
                    zone.severity === "red"
                      ? "bg-red-600"
                      : zone.severity === "orange"
                      ? "bg-orange-600"
                      : "bg-amber-600"
                  }`}
                >
                  {zone.severity}
                </span>
              </div>
              <div>
                <b className="text-xs md:text-sm text-slate-900 block font-bold leading-snug">
                  {zone.title}
                </b>
                <p className="text-xs text-slate-500 mt-0.5 leading-relaxed">
                  {zone.text}
                </p>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Step-by-Step Precautions with Tailwind */}
      <div className="bg-white border border-[#e2dad5] rounded-2xl p-4 md:p-5 mb-3.5 shadow-xs">
        <h3 className="text-sm md:text-base font-extrabold text-slate-900 mb-1.5">
          Step-by-step precautions
        </h3>
        <p className="text-xs text-slate-500 mb-2.5 leading-relaxed">
          Following WHO and national guidance for the general public, poultry/dairy workers, forest workers, and residents near outbreak clusters.
        </p>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-2.5 mt-2">
          {data.precautions.map((step) => (
            <div
              key={step.num}
              className="grid grid-cols-[30px_1fr] gap-2.5 items-start bg-white border border-[#efe9e5] rounded-xl p-3 shadow-xs"
            >
              <div className="w-7 h-7 rounded-full bg-[#1f2a44] !text-white text-xs font-extrabold flex items-center justify-center shrink-0">
                {step.num}
              </div>
              <div>
                <h5 className="text-xs md:text-sm font-bold text-slate-900 leading-snug m-0">
                  {step.title}
                  <span className="inline-block text-[9.5px] font-extrabold tracking-wider uppercase px-1.5 py-0.5 rounded bg-sky-100 text-sky-800 ml-1.5 align-middle">
                    {step.source}
                  </span>
                </h5>
                <p className="text-xs text-slate-500 mt-1 leading-relaxed">
                  {step.desc}
                </p>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Reference Sources with Tailwind */}
      <div className="mb-6">
        <h2 className="text-base md:text-lg font-extrabold text-slate-900 mb-1">
          Reference sources
        </h2>
        <p className="text-xs text-slate-500 mb-3">
          Official epidemiological fact sheets, diagnostic standards, and national action guidelines.
        </p>
        <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-3">
          {data.references.map((ref, idx) => (
            <a
              key={idx}
              className="bg-white border border-[#e2dad5] hover:border-[#1f2a44] rounded-xl p-4 no-underline grid grid-cols-[auto_1fr_auto] gap-3.5 items-start transition-all hover:shadow-md hover:-translate-y-0.5 text-inherit group"
              href={ref.url}
              target="_blank"
              rel="noopener noreferrer"
            >
              <div className="w-10 h-10 rounded-lg flex items-center justify-center bg-slate-100 text-[#1f2a44] shrink-0">
                <svg
                  xmlns="http://www.w3.org/2000/svg"
                  width="18"
                  height="18"
                  viewBox="0 0 24 24"
                  fill="none"
                  stroke="currentColor"
                  strokeWidth="2"
                  strokeLinecap="round"
                  strokeLinejoin="round"
                >
                  <circle cx="12" cy="12" r="10" />
                  <path d="M12 6v6l4 2" />
                </svg>
              </div>
              <div className="min-w-0">
                <span
                  className={`inline-block text-[10px] font-extrabold tracking-wider uppercase px-2 py-0.5 rounded-full ${
                    ref.type === "who"
                      ? "bg-blue-100 text-[#1f2a44]"
                      : ref.type === "woah"
                      ? "bg-amber-100 text-amber-800"
                      : ref.type === "dahd"
                      ? "bg-stone-200 text-amber-950"
                      : ref.type === "icmr"
                      ? "bg-teal-100 text-teal-800"
                      : "bg-purple-100 text-purple-800"
                  }`}
                >
                  {ref.tag}
                </span>
                <h4 className="text-sm font-bold text-slate-900 mt-1.5 leading-snug">
                  {ref.title}
                </h4>
                <p className="text-xs text-slate-500 mt-1 leading-relaxed">
                  {ref.desc}
                </p>
              </div>
              <span
                className="text-[#0f766e] font-extrabold text-base group-hover:translate-x-0.5 transition-transform"
                aria-hidden="true"
              >
                ↗
              </span>
            </a>
          ))}
        </div>
      </div>
    </div>
  );
}
