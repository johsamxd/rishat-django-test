import { useCart } from "@/contexts/CartContext";
import { Link } from "react-router";

export default function Header() {
  const { cart } = useCart();
  return (
    <header className="p-5  border-2  rounded-2xl flex justify-between items-center">
      <Link to="/" className="text-2xl font-bold">
        Test app
      </Link>
      <div>
        <Link to="/cart" className="flex gap-2.5">
          Корзина
          {cart.length > 0 && (
            <div className="bg-foreground rounded-full text-white size-5 items-center self-center flex justify-center">
              {cart.length}
            </div>
          )}
        </Link>
      </div>
    </header>
  );
}
