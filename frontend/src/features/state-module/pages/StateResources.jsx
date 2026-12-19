import ResourcePage from "../../cohv-module/Resource/pages/ResourcePage.jsx";
import { usePortal } from "../api.js";

export default function StateResources() {
  const { mode } = usePortal();
  return <ResourcePage state={mode === "state"} nohm={mode === "nohm"} />;
}
