import useClients from "@/contexts/ClientContext";
import { useQuery } from "@tanstack/react-query";
import { ItemCard } from "./components/ItemCard";

export default function ItemsPage() {
  const { itemsClient } = useClients();

  const { data } = useQuery({
    queryKey: ["items"],
    queryFn: () => itemsClient.itemsList(undefined, undefined),
  });

  return (
    <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-5">
      {data?.data?.results?.map((i) => (
        <ItemCard key={i.id} item={i} />
      ))}
    </div>
  );
}
