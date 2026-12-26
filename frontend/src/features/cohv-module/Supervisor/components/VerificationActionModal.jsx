import React, { useEffect, useState } from "react";
import { apiAuthPost } from "../../../../lib/api.js";
import { useApiQuery } from "../../../../store/api.js";

const ESCALATION_TABS = [
  { key: "INTER_DEPARTMENT", label: "Other Department", hint: "Same state & district" },
  { key: "DISTRICT_NODAL", label: "District Nodal", hint: "District authority" },
  { key: "STATE_NODAL", label: "State Nodal", hint: "State authority" },
];

export default function VerificationActionModal({
  record,
  targetStatus,
  onClose,
  onCompleted,
  onUnauthorized,
}) {
  const isEscalate = targetStatus === "ESCALATED";
  const [tab, setTab] = useState("INTER_DEPARTMENT");
  const [selectedDeptId, setSelectedDeptId] = useState(null);
  const [selectedSupervisorId, setSelectedSupervisorId] = useState(null);
  const [remarks, setRemarks] = useState("");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");

  const targetsQuery = useApiQuery(
    `/api/supervisors/me/verifications/${record?.record_type}/${record?.record_id}/targets`,
    {},
    { auth: true, skip: !isEscalate || !record?.record_id, refetchOnMountOrArgChange: true }
  );
  const targets = targetsQuery.currentData;
  const selectedDept = targets?.departments?.find((d) => d.department_id === selectedDeptId) || null;
  const requiresSupervisorPick = Boolean(selectedDept && selectedDept.supervisors.length > 0);

  useEffect(() => {
    if (!record) return;
    const prevOverflow = document.body.style.overflow;
    document.body.style.overflow = "hidden";
    const onKeyDown = (event) => {
      if (event.key === "Escape") onClose?.();
    };
    window.addEventListener("keydown", onKeyDown);
    return () => {
      document.body.style.overflow = prevOverflow;
      window.removeEventListener("keydown", onKeyDown);
    };
  }, [record, onClose]);

  useEffect(() => {
    setError("");
  }, [tab, selectedDeptId, selectedSupervisorId, remarks]);

  if (!record || !targetStatus) return null;

  const chooseDept = (dept) => {
    setSelectedDeptId(dept.department_id);
    setSelectedSupervisorId(dept.supervisors.length === 1 ? dept.supervisors[0].supervisor_id : null);
  };

  const handleSubmit = async () => {
    if (busy) return;
    setError("");
    const trimmed = remarks.trim();
    if (!trimmed) {
      setError(
        isEscalate
          ? "Please enter remarks explaining why this report is being escalated."
          : "Please enter remarks explaining what the volunteer needs to correct."
      );
      return;
    }
    if (isEscalate && tab === "INTER_DEPARTMENT") {
      if (!selectedDept) {
        setError("Select a department in the same district.");
        return;
      }
      if (requiresSupervisorPick && !selectedSupervisorId) {
        setError(`Select a supervisor from ${selectedDept.department_name}.`);
        return;
      }
    }
    setBusy(true);
    try {
      const payload = {
        action: targetStatus,
        remarks: trimmed,
        ...(isEscalate
          ? {
              escalation_type: tab,
              ...(tab === "INTER_DEPARTMENT"
                ? {
                    department_id: selectedDept.department_id,
                    ...(selectedSupervisorId ? { target_supervisor_id: selectedSupervisorId } : {}),
                  }
                : {}),
            }
          : {}),
      };
      const res = await apiAuthPost(
        `/api/supervisors/me/verifications/${record.record_type}/${record.record_id}/action`,
        payload
      );
      onCompleted?.(res);
    } catch (err) {
      if (err.status === 401) {
        onUnauthorized?.();
        return;
      }
      setError(err.message || "Failed to update report status.");
    } finally {
      setBusy(false);
    }
  };

  const selectedSupName = selectedDept?.supervisors?.find((s) => s.supervisor_id === selectedSupervisorId)?.supervisor_name;
  const submitDisabled =
    busy ||
    (isEscalate && targetsQuery.isLoading) ||
    (isEscalate && tab === "INTER_DEPARTMENT" && (!selectedDept || (requiresSupervisorPick && !selectedSupervisorId)));

  return (
    <div
      className="fixed inset-0 z-50 bg-slate-950/60 backdrop-blur-sm flex items-center justify-center p-4 sm:p-6"
      onClick={onClose}
      role="dialog"
      aria-modal="true"
      aria-label={isEscalate ? "Escalate report" : "Return report for correction"}
    >
      <div
        className="bg-white rounded-2xl w-full max-w-2xl max-h-[88vh] overflow-hidden shadow-2xl border border-slate-200 flex flex-col"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="shrink-0 px-6 py-4 bg-white border-b border-slate-200 flex items-start justify-between gap-4">
          <div className="min-w-0">
            <div className="flex flex-wrap items-center gap-2">
              <span className="font-mono text-xs font-bold text-slate-600 tracking-wider">{record.record_code}</span>
              <span className="px-2 py-0.5 rounded-full text-[10px] font-bold uppercase tracking-wide bg-teal-50 text-teal-700 border border-teal-200">
                {record.type_label}
              </span>
            </div>
            <h3 className="text-lg font-extrabold text-slate-900 m-0 mt-1.5 leading-tight">
              {isEscalate ? "Escalate report" : "Return report for correction"}
            </h3>
            <p className="text-xs text-slate-500 m-0 mt-0.5">
              Volunteer: {record.volunteer_name || "—"}
              {record.village_name ? ` · ${record.village_name}` : ""}
              {isEscalate && targets?.district_name ? `, ${targets.district_name}` : ""}
            </p>
          </div>
          <button
            type="button"
            onClick={onClose}
            aria-label="Close"
            className="shrink-0 w-8 h-8 rounded-lg flex items-center justify-center text-slate-400 hover:text-slate-700 hover:bg-slate-100 text-xl leading-none cursor-pointer"
          >
            ×
          </button>
        </div>

        <div className="flex-1 overflow-y-auto px-6 py-5 space-y-5">
          {isEscalate && (
            <>
              <div className="grid grid-cols-3 gap-2" role="tablist" aria-label="Escalation target">
                {ESCALATION_TABS.map((item) => {
                  const active = tab === item.key;
                  return (
                    <button
                      key={item.key}
                      type="button"
                      role="tab"
                      aria-selected={active}
                      onClick={() => setTab(item.key)}
                      className={`flex flex-col items-start gap-0.5 rounded-xl border px-3.5 py-2.5 text-left transition-all cursor-pointer ${
                        active
                          ? "bg-[#802b48] border-[#802b48] text-white shadow-sm"
                          : "bg-white border-slate-200 text-slate-700 hover:border-slate-300 hover:bg-slate-50"
                      }`}
                    >
                      <span className={`text-xs font-bold ${active ? "text-white" : "text-slate-900"}`}>{item.label}</span>
                      <span className={`text-[10px] ${active ? "text-white/80" : "text-slate-500"}`}>{item.hint}</span>
                    </button>
                  );
                })}
              </div>

              {targetsQuery.isLoading ? (
                <div className="space-y-2 animate-pulse">
                  {Array.from({ length: 3 }).map((_, i) => (
                    <div key={i} className="h-14 rounded-xl bg-slate-100 border border-slate-200" />
                  ))}
                </div>
              ) : targetsQuery.error ? (
                <div className="rounded-xl border border-red-200 bg-red-50 px-4 py-3 text-xs text-red-700" role="alert">
                  {targetsQuery.error.message || "Unable to load escalation recipients."}
                </div>
              ) : tab === "INTER_DEPARTMENT" ? (
                <div className="space-y-4">
                  <div className="space-y-1.5">
                    <label htmlFor="verif-esc-dept" className="text-[11px] font-bold text-slate-600 uppercase tracking-wider block">
                      1. Select department in {targets?.district_name || "this district"}{targets?.state_name ? `, ${targets.state_name}` : ""}
                    </label>
                    <select
                      id="verif-esc-dept"
                      value={selectedDeptId || ""}
                      onChange={(e) => {
                        const id = Number(e.target.value);
                        const dept = targets?.departments?.find((d) => d.department_id === id);
                        if (dept) chooseDept(dept);
                        else {
                          setSelectedDeptId(null);
                          setSelectedSupervisorId(null);
                        }
                      }}
                      className="w-full h-10 rounded-xl border border-slate-300 bg-white px-3 text-sm text-slate-900 focus:outline-none focus:border-[#802b48] focus:ring-2 focus:ring-[#802b48]/15"
                    >
                      <option value="">— Choose department —</option>
                      {targets?.departments?.map((dept) => (
                        <option key={dept.department_id} value={dept.department_id}>
                          {dept.department_name} ({dept.supervisor_count} active supervisor{dept.supervisor_count === 1 ? "" : "s"})
                        </option>
                      ))}
                    </select>
                  </div>

                  {selectedDept && (
                    <div className="space-y-2">
                      <span className="text-[11px] font-bold text-slate-600 uppercase tracking-wider block">
                        2. Select supervisor ({selectedDept.department_name})
                      </span>
                      {selectedDept.supervisors.length > 0 ? (
                        <div className="space-y-2">
                          {selectedDept.supervisors.map((sup) => {
                            const checked = selectedSupervisorId === sup.supervisor_id;
                            return (
                              <label
                                key={sup.supervisor_id}
                                className={`flex items-center gap-3 rounded-xl border px-4 py-3 cursor-pointer transition-all ${
                                  checked
                                    ? "border-[#802b48] bg-[#802b48]/5"
                                    : "border-slate-200 bg-white hover:border-slate-300 hover:bg-slate-50"
                                }`}
                              >
                                <input
                                  type="radio"
                                  name="verif-target-supervisor"
                                  className="accent-[#802b48]"
                                  checked={checked}
                                  onChange={() => setSelectedSupervisorId(sup.supervisor_id)}
                                />
                                <div className="min-w-0 flex-1">
                                  <div className="text-sm font-bold text-slate-900">{sup.supervisor_name}</div>
                                  <div className="text-xs text-slate-500 mt-0.5">
                                    {[sup.designation, sup.supervisor_code].filter(Boolean).join(" · ") || selectedDept.department_name}
                                  </div>
                                </div>
                              </label>
                            );
                          })}
                        </div>
                      ) : (
                        <div className="rounded-xl border border-slate-200 bg-slate-50 px-4 py-3 text-xs text-slate-600">
                          No active supervisor found in {selectedDept.department_name} for this district. Escalating will still log it for the department.
                        </div>
                      )}
                    </div>
                  )}
                </div>
              ) : tab === "DISTRICT_NODAL" ? (
                <div className="space-y-2">
                  <span className="text-[11px] font-bold text-slate-600 uppercase tracking-wider block">
                    District Nodal Officer — {targets?.district_name || "District"}
                  </span>
                  {targets?.district_nodal?.length ? (
                    targets.district_nodal.map((adm) => (
                      <div key={adm.admin_id} className="rounded-xl border border-amber-200 bg-amber-50/60 px-4 py-3">
                        <div className="text-sm font-bold text-slate-900">{adm.account_name}</div>
                        <div className="text-xs text-slate-600 mt-0.5">{adm.scope_label || targets?.district_name} · {adm.email}</div>
                      </div>
                    ))
                  ) : (
                    <div className="rounded-xl border border-slate-200 bg-slate-50 px-4 py-3 text-xs text-slate-600">
                      No active District Nodal account mapped to {targets?.district_name || "this district"} yet. Escalation will still be logged.
                    </div>
                  )}
                </div>
              ) : (
                <div className="space-y-2">
                  <span className="text-[11px] font-bold text-slate-600 uppercase tracking-wider block">
                    State Nodal Officer — {targets?.state_name || "State"}
                  </span>
                  {targets?.state_nodal?.length ? (
                    targets.state_nodal.map((adm) => (
                      <div key={adm.admin_id} className="rounded-xl border border-rose-200 bg-rose-50/60 px-4 py-3">
                        <div className="text-sm font-bold text-slate-900">{adm.account_name}</div>
                        <div className="text-xs text-slate-600 mt-0.5">{adm.scope_label || targets?.state_name} · {adm.email}</div>
                      </div>
                    ))
                  ) : (
                    <div className="rounded-xl border border-slate-200 bg-slate-50 px-4 py-3 text-xs text-slate-600">
                      No active State Nodal account mapped to {targets?.state_name || "this state"} yet. Escalation will still be logged.
                    </div>
                  )}
                </div>
              )}
            </>
          )}

          <div className="space-y-1.5">
            <label htmlFor="verif-remarks" className="text-[11px] font-bold text-slate-600 uppercase tracking-wider block">
              Remarks <span className="text-red-600">*</span>
            </label>
            <textarea
              id="verif-remarks"
              rows={3}
              maxLength={1000}
              value={remarks}
              onChange={(e) => setRemarks(e.target.value)}
              placeholder={
                isEscalate
                  ? "Explain why this report needs review from the selected department or nodal authority…"
                  : "Tell the volunteer exactly what needs to be corrected before resubmission…"
              }
              className="w-full rounded-xl border border-slate-300 px-3.5 py-2.5 text-sm text-slate-800 placeholder:text-slate-400 focus:outline-none focus:border-[#802b48] focus:ring-2 focus:ring-[#802b48]/15"
            />
            <p className="text-[11px] text-slate-500 m-0">
              The volunteer will automatically receive an in-app notification with this update.
            </p>
          </div>

          {error && (
            <div className="rounded-xl border border-red-200 bg-red-50 px-3.5 py-2.5 text-xs font-semibold text-red-700" role="alert">
              {error}
            </div>
          )}
        </div>

        <div className="shrink-0 px-6 py-3.5 border-t border-slate-200 bg-slate-50 flex items-center justify-end gap-2.5">
          <button
            type="button"
            disabled={busy}
            onClick={onClose}
            className="px-4 py-2 rounded-lg border border-slate-300 text-xs font-bold text-slate-700 bg-white hover:bg-slate-100 cursor-pointer disabled:opacity-50"
          >
            Cancel
          </button>
          <button
            type="button"
            disabled={submitDisabled}
            onClick={handleSubmit}
            className="px-5 py-2 rounded-lg border-0 text-xs font-bold text-white bg-[#802b48] hover:bg-[#6d243d] cursor-pointer shadow-sm disabled:opacity-50 disabled:cursor-not-allowed"
          >
            {busy
              ? "Saving…"
              : isEscalate
                ? selectedSupName
                  ? `Escalate to ${selectedSupName}`
                  : "Escalate report"
                : "Return to volunteer"}
          </button>
        </div>
      </div>
    </div>
  );
}
