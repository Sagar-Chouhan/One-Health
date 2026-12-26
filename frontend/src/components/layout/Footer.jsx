import { useToast } from "../../shell/ToastContext.jsx";

export default function Footer({ mode }) {
  const toast = useToast();
  const links = ["Website Policies", "Accessibility Statement", "Help", "Contact Us", "Feedback"];
  const isLogin = mode === "login";

  return (
    <>
      {!isLogin && (
        <section className="bg-white border-t border-[#e2dad5] mt-12 py-4 px-4 md:px-8" aria-label="National Centre for Disease Control">
          <div className="w-full flex items-center justify-center gap-4 text-xs text-slate-500">
            <span className="font-medium text-slate-600">National Centre for Disease Control</span>
            <div className="flex items-center gap-3.5">
                   <img className="h-8 w-auto object-contain" src="/assets/img/ncdc.png" alt="National Centre for Disease Control" />
            </div>
          </div>
        </section>
      )}
      <div className="h-1 bg-[#802b48] w-full" aria-hidden="true" />
      <footer className="bg-[#0f1b2d] text-slate-200">
        <div className="w-full flex flex-wrap items-center justify-between gap-4 py-3 px-4 md:px-8">
          <div className="flex items-center gap-3">
            <img
              className="w-10 h-10 shrink-0 object-contain drop-shadow-xs"
              src="/assets/logos/logo.png"
              alt="SETU"
            />
            <div className="leading-tight">
              <b className="block font-extrabold text-sm md:text-base text-white tracking-wide leading-tight">
                SETU
              </b>
              <small className="block text-xs text-slate-400 mt-0.5 leading-tight">
                Bridging the Silos
              </small>
            </div>
          </div>
          <nav className="flex flex-wrap items-center gap-0 text-xs" aria-label="Footer">
            {links.map((link, idx) => (
              <a
                key={link}
                href="#"
                className={`text-slate-300 hover:text-white px-3 py-0.5 no-underline hover:underline transition-colors ${
                  idx > 0 ? "border-l border-white/20" : ""
                }`}
                onClick={(event) => {
                  event.preventDefault();
                  toast(`${link} — preview only`);
                }}
              >
                {link}
              </a>
            ))}
          </nav>
        </div>
        <div className="bg-[#070e18] text-slate-400 text-xs py-2 px-4 md:px-8">
          <div className="w-full flex flex-wrap justify-between items-center gap-2">
            <p className="m-0 leading-normal">
              Content owned by National Centre for Disease Control, Ministry of Health and Family Welfare, Government of India.
            </p>
            <p className="m-0 leading-normal text-slate-400">For authorised government users only.</p>
          </div>
        </div>
      </footer>
    </>
  );
}
