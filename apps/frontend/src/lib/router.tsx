import { BrowserRouter, Route, Routes } from "react-router";
import ItemsPage from "../pages/ItemsPage";

export default function AppRouter() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<ItemsPage />} />
        <Route path="/items/:itemId" element={<ItemsPage />} />
      </Routes>
    </BrowserRouter>
  );
}
