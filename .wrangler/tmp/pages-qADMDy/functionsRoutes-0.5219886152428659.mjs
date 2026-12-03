import { onRequestGet as __api_proxy_ts_onRequestGet } from "/Users/fauzanfathurrahman/Downloads/Fauzan/Code/favzqn.github.io/functions/api/proxy.ts"

export const routes = [
    {
      routePath: "/api/proxy",
      mountPath: "/api",
      method: "GET",
      middlewares: [],
      modules: [__api_proxy_ts_onRequestGet],
    },
  ]