import { themeConfig } from '@/config'

/**
 * Append the brand to a page title only when the result fits the ~60-char
 * SERP display. Long titles ship unbranded instead of getting truncated.
 */
export function seoTitle(base: string): string {
  const withBrand = `${base} · ${themeConfig.site.title}`
  return withBrand.length <= 60 ? withBrand : base
}
