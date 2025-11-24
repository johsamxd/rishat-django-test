import React, { createContext, useContext } from "react";
import axios, { type AxiosResponse } from "axios";
import { Configuration, ItemsApiFactory, OrdersApiFactory } from "../client";

export type ItemsClient = ReturnType<typeof ItemsApiFactory>;
export type OrdersClient = ReturnType<typeof OrdersApiFactory>;

interface IClientContext {
  itemsClient: ItemsClient;
  ordersClient: OrdersClient;
}

const defaultClientContext: IClientContext = {
  itemsClient: {} as ItemsClient,
  ordersClient: {} as OrdersClient,
};

const ClientContext = createContext(defaultClientContext);

export function ClientProvider({ children }: { children: React.ReactNode }) {
  const axiosClient = axios.create();

  axiosClient.interceptors.response.use(
    async (response: AxiosResponse) => response
  );

  const conf = new Configuration({
    basePath: import.meta.env.VITE_SERVER_URL,
  });

  const itemsClient = ItemsApiFactory(conf, "", axiosClient);
  const ordersClient = OrdersApiFactory(conf, "", axiosClient);

  return (
    <ClientContext.Provider
      value={{
        itemsClient,
        ordersClient,
      }}
    >
      {children}
    </ClientContext.Provider>
  );
}

// eslint-disable-next-line react-refresh/only-export-components
export default function useClients() {
  return useContext(ClientContext);
}
