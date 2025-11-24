import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import AppRouter from "@/components/router/router";
import { ClientProvider } from "@/contexts/ClientContext";
import CartProvider from "@/contexts/CartContext";
import { Toaster } from "@/components/ui/sonner";

function App() {
  return (
    <QueryClientProvider
      client={
        new QueryClient({
          defaultOptions: {
            queries: { retry: false, refetchOnWindowFocus: false },
          },
        })
      }
    >
      <ClientProvider>
        <CartProvider>
          <AppRouter />
          <Toaster />
        </CartProvider>
      </ClientProvider>
    </QueryClientProvider>
  );
}

export default App;
