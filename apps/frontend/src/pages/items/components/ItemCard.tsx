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
import { toast } from "sonner";

export function ItemCard({ item }: { item: Item }) {
  const { addToCart, isInCart } = useCart();

  return (
    <Card>
      <CardHeader>
        <CardTitle>{item.name}</CardTitle>
        <CardTitle>
          {item.price + " " + item?.currency?.toLocaleUpperCase()}
        </CardTitle>
      </CardHeader>
      <CardContent>
        <CardDescription>{item.description}</CardDescription>
      </CardContent>
      <CardFooter className="flex justify-end gap-2.5">
        <Button
          variant="ghost"
          onClick={() => {
            addToCart(item), toast.info("Товар добавлен в корзину!");
          }}
          disabled={isInCart(item.id)}
        >
          В корзину
        </Button>
        <Button onClick={() => {}}>Перейти</Button>
      </CardFooter>
    </Card>
  );
}
