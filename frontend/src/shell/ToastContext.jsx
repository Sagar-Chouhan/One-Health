import { createContext, useCallback, useContext, useRef, useState } from "react";

// Preview-only links (e.g. "Reports — next screen") pop a toast, same as the
// HTML build's data-toast behaviour.
const ToastContext = createContext(() => {});

export function useToast() {
  return useContext(ToastContext);
}

export function ToastProvider({ children }) {
  const [msg, setMsg] = useState("");
  const [show, setShow] = useState(false);
  const timer = useRef(null);

  const toast = useCallback((text) => {
    setMsg(text);
    setShow(true);
    clearTimeout(timer.current);
    timer.current = setTimeout(() => setShow(false), 2200);
  }, []);

  return (
    <ToastContext.Provider value={toast}>
      {children}
      <div
        className={`fixed left-1/2 bottom-6 -translate-x-1/2 bg-[#1f2a44] text-white px-4.5 py-2.5 rounded-lg text-sm shadow-xl z-50 max-w-[calc(100vw-32px)] transition-all duration-200 pointer-events-none ${
          show ? "opacity-100 translate-y-0" : "opacity-0 translate-y-2"
        }`}
        role="status"
        aria-live="polite"
      >
        {msg}
      </div>
    </ToastContext.Provider>
  );
}
