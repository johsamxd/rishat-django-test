import type { Item } from "@/client";
import { Button } from "@/components/ui/button";
import {
  Card,
  CardContent,
  CardDescription,
  CardFooter,
  CardHeader,
  CardTitle,
} from "@/components/ui/card";
import { useCart } from "@/contexts/CartContext";
import { priceFormatter } from "@/lib/utils";
import { Link } from "react-router";
import { toast } from "sonner";

export function ItemCard({ item }: { item: Item }) {
  const { addToCart, removeFromCart, isInCart } = useCart();

  return (
    <Card>
      <CardHeader>
        <CardTitle>{item.name}</CardTitle>
        <CardTitle>
          {priceFormatter(item.price) +
            " " +
            item?.currency?.toLocaleUpperCase()}
        </CardTitle>
      </CardHeader>
      <CardContent>
        <CardDescription>{item.description}</CardDescription>
      </CardContent>
      <CardFooter className="flex justify-end gap-2.5">
        {isInCart(item.id) ? (
          <Button
            variant="destructive"
            onClick={() => {
              removeFromCart(item.id), toast.info("Товар с корзины удален!");
            }}
          >
            Удалить
          </Button>
        ) : (
          <Button
            variant="ghost"
            onClick={() => {
              addToCart(item), toast.info("Товар добавлен в корзину!");
            }}
          >
            В корзину
          </Button>
        )}
        <Link to={"/item/" + item.id}>
          <Button onClick={() => {}}>Перейти</Button>
        </Link>
      </CardFooter>
    </Card>
  );
}
