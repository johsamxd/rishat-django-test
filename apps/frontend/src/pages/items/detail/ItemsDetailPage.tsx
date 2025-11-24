import type { Item } from "@/client";
import { Button } from "@/components/ui/button";
import { useCart } from "@/contexts/CartContext";
import useClients from "@/contexts/ClientContext";
import { priceFormatter } from "@/lib/utils";
import { useQuery } from "@tanstack/react-query";
import { Link, useParams } from "react-router";
import { toast } from "sonner";

export default function ItemsDetailPage() {
  const { itemsClient } = useClients();
  const { itemId } = useParams<{ itemId: string }>();
  const { addToCart, removeFromCart, isInCart } = useCart();

  const { data } = useQuery({
    queryKey: ["items", itemId],
    queryFn: () => itemsClient.itemsRetrieve(parseInt(itemId ?? "0")),
    enabled: !!itemId,
  });

  return (
    <div className="space-y-5">
      <div>
        <h1 className="text-4xl font-semibold">{data?.data?.name}</h1>
        <h2 className="text-2xl font-semibold">
          {priceFormatter(data?.data?.price ?? 0) +
            " " +
            data?.data?.currency?.toLocaleUpperCase()}
        </h2>
      </div>

      <p>{data?.data?.description}</p>

      <div>
        {isInCart(data?.data?.id ?? 0) ? (
          <div className="space-x-2.5">
            <Button
              variant="destructive"
              onClick={() => {
                removeFromCart(data?.data?.id ?? 0),
                  toast.info("Товар с корзины удален!");
              }}
            >
              Удалить
            </Button>
            <Link to={"/cart"}>
              <Button onClick={() => {}}>Перейти в корзину</Button>
            </Link>
          </div>
        ) : (
          <Button
            variant="ghost"
            onClick={() => {
              addToCart(data?.data ?? ({} as Item)),
                toast.info("Товар добавлен в корзину!");
            }}
          >
            В корзину
          </Button>
        )}
      </div>
    </div>
  );
}
