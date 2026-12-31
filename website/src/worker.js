// linieno.com – serves the static site from ./public.
// Its only logic: www.linieno.com redirects permanently to linieno.com (same path and query).
export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.hostname === "www.linieno.com") {
      url.hostname = "linieno.com";
      return Response.redirect(url.toString(), 301);
    }
    return env.ASSETS.fetch(request);
  },
};
