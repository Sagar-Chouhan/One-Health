import ResourcePage from "@/features/cohv-module/Resource/pages/ResourcePage.jsx";
import { usePortal } from "@/features/state-module/api.js";

export default function StateResources() {
  const { mode } = usePortal();
  return <ResourcePage state={mode === "state"} nohm={mode === "nohm"} />;
}
