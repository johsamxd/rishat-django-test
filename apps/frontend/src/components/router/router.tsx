import { BrowserRouter, Route, Routes } from "react-router";
import ItemsPage from "../../pages/items/ItemsPage";
import Layout from "@/components/layout/Layout";
import CartPage from "@/pages/cart/CartPage";

export default function AppRouter() {
  return (
    <BrowserRouter>
      <Routes>
        <Route element={<Layout />}>
          <Route path="/" element={<ItemsPage />} />
          <Route path="/items/:itemId" element={<ItemsPage />} />
          <Route path="/cart" element={<CartPage />} />
        </Route>
      </Routes>
    </BrowserRouter>
  );
}
