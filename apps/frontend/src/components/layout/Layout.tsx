import { Outlet } from "react-router";
import Header from "./components/Header";

export default function Layout() {
  return (
    <div className="bg-background min-h-screen space-y-10 p-5">
      <Header />
      <div>
        <Outlet />
      </div>
    </div>
  );
}
