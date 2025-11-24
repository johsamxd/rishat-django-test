import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import AppRouter from "@/lib/router";
import { ClientProvider } from "@/contexts/ClientContext";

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
        <AppRouter />
      </ClientProvider>
    </QueryClientProvider>
  );
}

export default App;
