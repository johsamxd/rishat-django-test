import { useCart } from "@/contexts/CartContext";
import { Button } from "@/components/ui/button";
import useClients from "@/contexts/ClientContext";
import { useMutation, useQuery } from "@tanstack/react-query";
import { toast } from "sonner";
import { Link } from "react-router";
import { Input } from "@/components/ui/input";
import { Tabs, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { useEffect, useState } from "react";
import type { Discount, OrderRequest, Tax } from "@/client";

export default function CartPage() {
  const { cart, removeFromCart, total, clearCart } = useCart();
  const { ordersClient } = useClients();
  const [tax, setTax] = useState<Tax | undefined>(undefined);
  const [selectedTaxValue, setSelectedTaxValue] = useState<string>("");
  const [discount, setDiscount] = useState<Discount | undefined>(undefined);
  const [code, setCode] = useState<string>("");

  const { data: taxes } = useQuery({
    queryKey: ["taxes"],
    queryFn: () => ordersClient.ordersTaxesList(undefined, undefined),
  });

  const { mutateAsync: createOrder, isPending: isCreateOrderPending } =
    useMutation({
      mutationFn: (payload: OrderRequest) => ordersClient.ordersCreate(payload),
    });

  const { mutateAsync: buy, isPending: isBuyPending } = useMutation({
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

  const { mutateAsync: checkDiscountMutation, isPending: isCheckPending } =
    useMutation({
      mutationFn: (code: string) => {
        return ordersClient.ordersDiscountsCheckRetrieve(code);
      },
      onSuccess: (res) => {
        setDiscount(res.data);
        toast.success(`Промокод применён: ${res.data.name}`);
      },
      onError: () => {
        toast.error("Промокод недействителен");
      },
    });

  const handleBuy = async () => {
    const order = await createOrder({
      items: cart.map((c) => c.item.id),
      currency: cart[0]?.item.currency ?? "usd",
      tax: tax?.id,
      discount: discount?.id,
    });
    await buy(order.data.id);
  };

  useEffect(() => {
    if (taxes?.data?.results?.length ?? 0 > 0) {
      const first = taxes?.data.results[0];
      setTax(first);
      setSelectedTaxValue(first?.name ?? "");
    }
  }, [taxes]);

  return (
    <div className="max-w-2xl mx-auto space-y-5">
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
          <Tabs value={selectedTaxValue}>
            <TabsList>
              {taxes?.data.results.map((t) => (
                <TabsTrigger
                  key={t.id}
                  value={t.name}
                  onClick={() => {
                    setSelectedTaxValue(t.name);
                    setTax(t);
                  }}
                >
                  {t.name}
                </TabsTrigger>
              ))}
            </TabsList>
          </Tabs>

          <div className="space-y-2.5">
            <label>
              Промокод{" "}
              <span className="text-xs text-gray-500">
                {discount && `(применен промокод ${discount.name})`}
              </span>
            </label>
            <Input value={code} onChange={(e) => setCode(e.target.value)} />
            <Button
              className="mr-3"
              onClick={() => checkDiscountMutation(code)}
              disabled={isCheckPending}
            >
              Применить промокод
            </Button>
          </div>

          <div className="text-lg font-semibold mb-3">
            <p>
              Итого: {total / 100} {cart[0]?.item?.currency?.toUpperCase()}{" "}
            </p>
            <p className="text-xs text-gray-500">
              (цена указана без учета налогов и скидок)
            </p>
          </div>

          <Button
            className="mr-3"
            onClick={handleBuy}
            disabled={isCreateOrderPending || isBuyPending}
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
