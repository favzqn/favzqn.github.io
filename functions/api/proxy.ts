// Cloudflare Pages Function — GET /api/proxy?url=...
// Fetches a remote page server-side so LinkCard can read its metadata without CORS issues.
type Handler = (ctx: { request: Request }) => Promise<Response>

export const onRequestGet: Handler = async ({ request }) => {
  const url = new URL(request.url)
  const target = url.searchParams.get('url')

  if (!target) {
    return new Response('Missing url param', { status: 400 })
  }

  try {
    const res = await fetch(target, {
      headers: {
        'User-Agent': 'Mozilla/5.0'
      }
    })
    const contentType = res.headers.get('content-type') || 'text/html'
    const data = await res.text()
    return new Response(data, {
      status: 200,
      headers: {
        'Content-Type': contentType,
        'Cache-Control': 'no-store',
        'Access-Control-Allow-Origin': '*'
      }
    })
  } catch {
    return new Response('Proxy error', { status: 500 })
  }
}