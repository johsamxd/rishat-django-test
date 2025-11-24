import { BrowserRouter, Route, Routes } from "react-router";
import Layout from "@/components/layout/Layout";
import ItemsPage from "@/pages/items/ItemsPage";
import CartPage from "@/pages/cart/CartPage";
import CartSuccessPage from "@/pages/cart/success/CartSuccessPage";
import CartCancelPage from "@/pages/cart/cancel/CartCancelPage";
import ItemsDetailPage from "@/pages/items/detail/ItemsDetailPage";

export default function AppRouter() {
  return (
    <BrowserRouter>
      <Routes>
        <Route element={<Layout />}>
          <Route path="/" element={<ItemsPage />} />
          <Route path="/item/:itemId" element={<ItemsDetailPage />} />
          <Route path="/cart" element={<CartPage />} />
          <Route path="/cart/success" element={<CartSuccessPage />} />
          <Route path="/cart/cancel" element={<CartCancelPage />} />
        </Route>
      </Routes>
    </BrowserRouter>
  );
}
