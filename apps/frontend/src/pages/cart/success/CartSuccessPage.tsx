import { Button } from "@/components/ui/button";
import { Link } from "react-router";

export default function CartSuccessPage() {
  return (
    <div className="h-[50vh] flex flex-col justify-center">
      <div className="flex justify-center items-center flex-col gap-2.5">
        <h1 className="text-3xl font-semibold">Оплата прошла успешно!</h1>
        <Link to="/">
          <Button variant={"link"}>Перейти на главную</Button>
        </Link>
      </div>
    </div>
  );
}
