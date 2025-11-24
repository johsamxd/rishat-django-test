import { useCart } from "@/contexts/CartContext";
import { Button } from "@/components/ui/button";
import useClients from "@/contexts/ClientContext";
import { useMutation } from "@tanstack/react-query";
import { toast } from "sonner";
import { Link } from "react-router";
import { Input } from "@/components/ui/input";

export default function CartPage() {
  const { cart, removeFromCart, total, clearCart } = useCart();
  const { ordersClient } = useClients();

  const createOrderMutation = useMutation({
    mutationFn: async () => {
      const payload = {
        items: cart.map((c) => c.item.id),
        currency: cart[0]?.item.currency ?? "usd",
      };
      const res = await ordersClient.ordersCreate(payload);
      return res.data;
    },
  });

  const buyMutation = useMutation({
    mutationFn: async (orderId: number) => {
      const res = await ordersClient.ordersBuyRetrieve(orderId);
      window.location.href = res.data.session_url;
    },
    onSuccess: () => {
      clearCart(), toast.success("Покупка успешно прошла!");
    },
    onError: () => {
      toast.success("Что-то пошло не так...");
    },
  });

  const handleBuy = async () => {
    const order = await createOrderMutation.mutateAsync();
    await buyMutation.mutateAsync(order.id);
  };

  return (
    <div className="max-w-2xl mx-auto py-10">
      <h1 className="text-2xl font-bold mb-5">Корзина</h1>

      {cart.length === 0 && (
        <div className="space-y-2.5">
          <p>Корзина пуста.</p>
          <Link to="/">
            <Button variant={"link"}>Перейти на главную</Button>
          </Link>
        </div>
      )}

      {cart.map((ci) => (
        <div
          key={ci.item.id}
          className="flex items-center justify-between p-3 border rounded mb-3"
        >
          <div>
            <div>{ci.item.name}</div>
            <div className="text-sm text-gray-500">
              {ci.item.price / 100} {ci?.item?.currency?.toUpperCase()}
            </div>
          </div>

          <div className="flex items-center gap-2">
            <Button
              variant="destructive"
              onClick={() => {
                removeFromCart(ci.item.id),
                  toast.info("Товар с корзины удален!");
              }}
            >
              Удалить
            </Button>
          </div>
        </div>
      ))}

      {cart.length > 0 && (
        <div className="mt-4 space-y-5">
          <div className="text-lg font-semibold mb-3">
            Итого: {total / 100} {cart[0]?.item?.currency?.toUpperCase()}
          </div>

          <div>
            <label>Промокод</label>
            <Input />
            <Button
              className="mr-3"
              onClick={handleBuy}
              disabled={buyMutation.isPending}
            >
              Применить
            </Button>
          </div>

          <Button
            className="mr-3"
            onClick={handleBuy}
            disabled={buyMutation.isPending}
          >
            Оформить заказ
          </Button>

          <Button variant="outline" onClick={clearCart}>
            Очистить корзину
          </Button>
        </div>
      )}
    </div>
  );
}
