import { useEffect, useId, useRef, useState } from "react";
import { buttonStyle, dangerStyle, inputStyle, label, primaryStyle } from "./fields.js";

const booleanChoices = [["true", "Yes"], ["false", "No"]];
const statusChoices = [["true", "Active"], ["false", "Inactive"]];

function RecordSelect({ control, labelId, choices, value, multiple = false, onValueChange }) {
  const placeholder = control.required ? "Choose an option" : "Default";
  const initialValue = multiple ? (value ?? []).map(String) : value == null ? "" : String(value);
  const [selectedValue, setSelectedValue] = useState(multiple ? "" : initialValue);
  const [open, setOpen] = useState(false);
  const [activeIndex, setActiveIndex] = useState(0);
  const containerRef = useRef(null);
  const triggerRef = useRef(null);
  const menuRef = useRef(null);
  const listboxId = useId();
  const options = control.required ? choices : [["", placeholder], ...choices];
  const selectedIndex = options.findIndex(([key]) => key === selectedValue);

  useEffect(() => {
    if (!multiple) setSelectedValue(initialValue);
  }, [initialValue, multiple]);

  useEffect(() => {
    if (!open) return undefined;
    function closeOutside(event) {
      if (!containerRef.current?.contains(event.target)) setOpen(false);
    }
    document.addEventListener("pointerdown", closeOutside);
    return () => document.removeEventListener("pointerdown", closeOutside);
  }, [open]);

  useEffect(() => {
    if (!open) return;
    menuRef.current
      ?.querySelector(`[data-option-index="${activeIndex}"]`)
      ?.scrollIntoView({ block: "nearest" });
  }, [activeIndex, open]);

  function focusOption(index) {
    if (options.length === 0) return;
    setActiveIndex((index + options.length) % options.length);
  }

  function openOptions(index = selectedIndex >= 0 ? selectedIndex : 0) {
    focusOption(index);
    setOpen(true);
    requestAnimationFrame(() => {
      const container = containerRef.current;
      const dialog = container?.closest("dialog");
      if (container && dialog) {
        const containerRect = container.getBoundingClientRect();
        const dialogRect = dialog.getBoundingClientRect();
        const availableBelow = dialogRect.bottom - containerRect.bottom;
        const desiredSpace = Math.min(192, options.length * 36) + 8;
        if (availableBelow < desiredSpace) {
          dialog.scrollBy({ top: desiredSpace - availableBelow, behavior: "auto" });
        }
      }
      menuRef.current?.focus();
    });
  }

  function chooseOption(optionValue) {
    setSelectedValue(optionValue);
    onValueChange?.();
    setOpen(false);
    requestAnimationFrame(() => triggerRef.current?.focus());
  }

  function handleMenuKeyDown(event) {
    if (event.key === "Escape") {
      event.preventDefault();
      event.stopPropagation();
      setOpen(false);
      triggerRef.current?.focus();
    } else if (event.key === "ArrowDown") {
      event.preventDefault();
      focusOption(activeIndex + 1);
    } else if (event.key === "ArrowUp") {
      event.preventDefault();
      focusOption(activeIndex - 1);
    } else if (event.key === "Home") {
      event.preventDefault();
      focusOption(0);
    } else if (event.key === "End") {
      event.preventDefault();
      focusOption(options.length - 1);
    } else if (event.key === "Enter" || event.key === " ") {
      event.preventDefault();
      if (options[activeIndex]) chooseOption(options[activeIndex][0]);
    }
  }

  if (multiple) {
    return (
      <select
        {...control}
        className={`${control.className} min-h-[7rem]`}
        multiple
        size={4}
        defaultValue={initialValue}
        onChange={onValueChange}
      >
        {choices.map(([key, text]) => <option key={key} value={key}>{text}</option>)}
      </select>
    );
  }

  const selectedOption = choices.find(([key]) => key === selectedValue);
  return (
    <div ref={containerRef} className="relative w-full min-w-0">
      <input type="hidden" name={control.name} value={selectedValue} disabled={control.disabled} readOnly />
      <button
        ref={triggerRef}
        id={control.id}
        type="button"
        aria-labelledby={labelId}
        aria-haspopup="listbox"
        aria-expanded={open}
        aria-controls={listboxId}
        aria-required={control.required || undefined}
        disabled={control.disabled}
        className={`${control.className} flex h-11 items-center justify-between gap-2 text-left`}
        onClick={() => open ? setOpen(false) : openOptions()}
        onKeyDown={(event) => {
          if (event.key === "ArrowDown" || event.key === "ArrowUp") {
            event.preventDefault();
            openOptions(selectedIndex >= 0 ? selectedIndex : 0);
          } else if (event.key === "Enter" || event.key === " ") {
            event.preventDefault();
            openOptions();
          }
        }}
      >
        <svg
          aria-hidden="true"
          viewBox="0 0 20 20"
          fill="none"
          className={`order-2 h-4 w-4 shrink-0 text-slate-500 transition-transform ${open ? "rotate-180" : ""}`}
        >
          <path d="m6 8 4 4 4-4" stroke="currentColor" strokeLinecap="round" strokeLinejoin="round" strokeWidth="1.7" />
        </svg>
        <span className={`min-w-0 flex-1 truncate ${selectedOption ? "text-slate-900" : "text-slate-400"}`}>
          {selectedOption ? selectedOption[1] : placeholder}
        </span>
      </button>
      {open && (
        <div
          ref={menuRef}
          id={listboxId}
          role="listbox"
          aria-labelledby={labelId}
          aria-activedescendant={`${listboxId}-option-${activeIndex}`}
          tabIndex={0}
          onKeyDown={handleMenuKeyDown}
          className="absolute left-0 top-[calc(100%+0.25rem)] z-[60] max-h-48 w-full overflow-y-auto overscroll-contain rounded-lg border border-slate-200 bg-white py-1 shadow-xl outline-none"
        >
          {options.map(([key, text], index) => (
            <button
              key={key || "default"}
              id={`${listboxId}-option-${index}`}
              data-option-index={index}
              type="button"
              role="option"
              aria-selected={key === selectedValue}
              tabIndex={-1}
              onMouseMove={() => setActiveIndex(index)}
              onClick={() => chooseOption(key)}
              className={`flex min-h-9 w-full items-center px-3 py-2 text-left text-sm ${
                index === activeIndex
                  ? "bg-[#f6eaf0] text-[#802b48]"
                  : key === selectedValue
                    ? "bg-slate-50 text-slate-900"
                    : "text-slate-700 hover:bg-slate-50"
              }`}
            >
              <span className="min-w-0 truncate">{text}</span>
            </button>
          ))}
        </div>
      )}
    </div>
  );
}

function choicePair(choice) {
  return typeof choice === "object" ? [String(choice.value), choice.label] : [choice, choice];
}

function RecordInput({ field, value, disabled, id, labelId, onValueChange }) {
  const control = {
    id,
    name: field.name,
    className: `${inputStyle} w-full min-w-0`,
    required: field.required,
    disabled,
  };
  if (field.type === "boolean") {
    const choices = field.name === "is_active" ? statusChoices : booleanChoices;
    return <RecordSelect control={control} labelId={labelId} choices={choices} value={value == null ? "" : String(value)} onValueChange={onValueChange} />;
  }
  if (field.choices?.length) {
    return (
      <RecordSelect
        control={control}
        labelId={labelId}
        choices={field.choices.map(choicePair)}
        value={value}
        multiple={field.type === "multiple"}
        onValueChange={onValueChange}
      />
    );
  }
  return (
    <input
      {...control}
      className={`${control.className} h-11`}
      type={field.type === "integer" || field.type === "decimal" ? "number" : field.type === "date" ? "date" : field.type === "password" ? "password" : "text"}
      step={field.type === "decimal" ? "any" : undefined}
      min={field.minimum ?? undefined}
      max={field.maximum ?? undefined}
      maxLength={field.max_length ?? undefined}
      autoComplete={field.type === "password" ? "new-password" : undefined}
      defaultValue={value ?? ""}
    />
  );
}

function fieldValue(form, field) {
  if (field.type === "multiple") return form.getAll(field.name);
  const rawValue = String(form.get(field.name) ?? "");
  const value = field.type === "password" ? rawValue : rawValue.trim();
  if (!value) return null;
  if (field.type === "integer" || field.type === "decimal") return Number(value);
  if (field.type === "boolean") return value === "true";
  return value;
}

function sameValue(original, value) {
  if (!Array.isArray(value)) return original === value;
  const selections = new Set(original);
  return selections.size === value.length && value.every((item) => selections.has(item));
}

export default function MasterRecordDialog({ master, action, working, error, onClose, onSubmit }) {
  const dialog = useRef(null);
  const { mode, record } = action;
  const creating = mode === "create";
  const deleting = mode === "delete";
  const wideForm = ["volunteer_registration", "cohv_supervisor", "master_admin_account"].includes(master.name);
  const fields = creating ? master.create_fields : master.fields;
  const [validationError, setValidationError] = useState("");
  const superAdminRole = master.name === "master_admin_account" && record?.role_code === "SUPER_ADMIN";
  const locked = (name) => (name === "is_active" && record?.status_locked) || (name === "role_id" && superAdminRole);

  useEffect(() => {
    const element = dialog.current;
    element.showModal();
    return () => element.close();
  }, []);

  function submit(event) {
    event.preventDefault();
    if (deleting) {
      onSubmit({});
      return;
    }
    const form = new FormData(event.currentTarget);
    const requiredField = fields.find((field) => {
      if (!field.required || locked(field.name)) return false;
      const value = fieldValue(form, field);
      return value === null || value === "" || (Array.isArray(value) && value.length === 0);
    });
    if (requiredField) {
      const fieldLabel = requiredField.name === "department_id" ? "Department Name" : label(requiredField.name);
      setValidationError(`${fieldLabel} is required.`);
      return;
    }
    setValidationError("");
    const next = fields
      .filter(({ name }) => !locked(name))
      .map((field) => [field.name, fieldValue(form, field)])
      .filter(([name, value]) => creating ? value !== null : (!["pin", "password"].includes(name) || value !== null) && !sameValue(record[name], value));
    onSubmit(Object.fromEntries(next));
  }

  const actionLabel = deleting ? "Delete" : creating ? "Add" : "Edit";
  return (
    <dialog
      ref={dialog}
      aria-labelledby="master-record-title"
      className={`fixed inset-0 m-auto max-h-[90vh] w-[calc(100%-2rem)] overflow-y-auto rounded-2xl border border-slate-200 bg-white p-0 text-slate-900 shadow-2xl backdrop:bg-slate-900/50 ${wideForm ? "max-w-3xl" : "max-w-md"}`}
      onCancel={(event) => {
        event.preventDefault();
        if (!working) onClose();
      }}
    >
      <header className="border-b border-slate-200 px-5 py-4 sm:px-7">
        <h3 id="master-record-title" className="text-xl font-bold tracking-tight text-slate-900">
          {actionLabel} {master.label} record
        </h3>
        <p className="mt-1 text-sm font-normal text-slate-500">
          {deleting ? "This action cannot be undone." : creating ? "Enter the record details below." : "Update the fields you want to change."}
        </p>
        {record && master.name !== "cohv_supervisor" && (
          <p className="mt-2 text-xs font-medium text-slate-600">{label(master.key)} {record[master.key]}</p>
        )}
      </header>
      <form onSubmit={submit} onChange={() => setValidationError("")}>
        {deleting ? (
          <p className="px-5 py-6 text-sm text-slate-700 sm:px-7">
            Permanently delete <strong>{record[master.name === "master_admin_account" ? "account_name" : master.fields[0].name]}</strong>?
          </p>
        ) : (
          <fieldset
            disabled={working}
            className={`grid content-start gap-4 px-5 py-5 sm:px-7 ${wideForm ? "sm:grid-cols-2" : ""}`}
          >
            {fields.map((field) => {
              const fieldLabel = field.label || (field.name === "is_active" ? "Status" : field.name === "department_id" ? "Department Name" : label(field.name));
              const fieldId = `master-field-${field.name}`;
              const labelId = `${fieldId}-label`;
              return (
                <div key={field.name} className="grid min-w-0 content-start gap-1.5 text-sm font-semibold text-slate-700">
                  <label id={labelId} htmlFor={fieldId} className="cursor-pointer">
                    {fieldLabel}{field.required && <span className="ml-1 text-[#802b48]" aria-hidden="true">*</span>}
                  </label>
                  {field.name === "role_id" && superAdminRole ? <input id={fieldId} className={inputStyle} value={record.role_name || "Super Administrator"} readOnly /> : <RecordInput
                    field={field}
                    value={record?.[field.name]}
                    disabled={locked(field.name)}
                    id={fieldId}
                    labelId={labelId}
                    onValueChange={() => setValidationError("")}
                  />}
                  {locked(field.name) && <span className="text-xs font-normal text-slate-500">Managed by OneHealth</span>}
                  {field.type === "password" && !creating && <span className="text-xs font-normal text-slate-500">Leave blank to keep the current password.</span>}
                  {master.name === "master_admin_account" && field.name === "state_lgd_code" && (
                    <span className="text-xs font-normal text-slate-500">Required for State Admin accounts; leave blank for other roles.</span>
                  )}
                  {master.name === "master_admin_account" && field.name === "district_lgd_code" && (
                    <span className="text-xs font-normal text-slate-500">Required for District Admin accounts; leave blank for other roles.</span>
                  )}
                </div>
              );
            })}
          </fieldset>
        )}
        {(validationError || error) && (
          <p role="alert" className="mx-5 mb-4 rounded-lg bg-red-50 p-3 text-sm text-red-800 sm:mx-7">
            {validationError || error}
          </p>
        )}
        <div className="flex justify-end gap-2 border-t border-slate-200 bg-slate-50/80 px-5 py-4 sm:px-7">
          <button type="button" disabled={working} onClick={onClose} className={buttonStyle}>Cancel</button>
          <button type="submit" disabled={working} className={deleting ? dangerStyle : primaryStyle}>
            {deleting ? (working ? "Deleting…" : "Delete") : (working ? "Saving…" : "Save")}
          </button>
        </div>
      </form>
    </dialog>
  );
}
