## Technical SEO Audit

### Crawlability

**Robots.txt**
- Check for unintentional blocks
- Verify important pages allowed
- Check sitemap reference

**XML Sitemap**
- If present, accessible and valid; a sitemap is useful but not universally required
- If submitted to Search Console, inspect its status and reported issues; lack of submission alone is not a defect
- Contains only canonical, indexable URLs
- Reflects significant changes; accurate lastmod, not routine date refreshes
- Proper formatting

**Site Architecture**
- Important pages easy to discover through useful internal links; no universal three-click ranking requirement
- Logical hierarchy
- Internal linking structure
- No orphan pages

**Crawl Budget Issues** (for large sites)
- Parameterized URLs under control
- Faceted navigation handled properly
- Infinite scroll with pagination fallback
- Session IDs not in URLs

### Indexation

**Index Status**
- site:domain.com as a partial visibility clue, not an exhaustive index inventory
- Search Console coverage report
- Compare indexed vs. expected

**Indexation Issues**
- Noindex tags on important pages
- Canonicals pointing wrong direction
- Redirect chains/loops
- Soft 404s
- Duplicate content without canonicals

**Canonicalization**
- Canonical signals consistent where needed; missing a tag alone is not a universal defect
- Self-referencing canonicals on unique pages
- HTTP → HTTPS canonicals
- www vs. non-www consistency
- Trailing slash consistency

### Site Speed & Core Web Vitals

**Core Web Vitals**
- LCP (Largest Contentful Paint): <= 2.5s at the 75th percentile of field data
- INP (Interaction to Next Paint): <= 200ms at the 75th percentile of field data
- CLS (Cumulative Layout Shift): <= 0.1 at the 75th percentile of field data

**Speed Factors**
- Server response time (TTFB)
- Image optimization
- JavaScript execution
- CSS delivery
- Caching headers
- CDN usage
- Font loading

**Tools**
- PageSpeed Insights
- WebPageTest
- Chrome DevTools
- Search Console Core Web Vitals report

### Mobile-Friendliness

- Responsive design (not separate m. site)
- Tap target sizes
- Viewport configured
- No horizontal scroll
- Same content as desktop
- Mobile-first indexing readiness

### Security & HTTPS

- HTTPS across entire site
- Valid SSL certificate
- No mixed content
- HTTP → HTTPS redirects
- HSTS header (bonus)

### URL Structure

- Readable, descriptive URLs
- Keywords in URLs where natural
- Consistent structure
- No unnecessary parameters
- Lowercase and hyphen-separated

---

## International SEO & Localization

When multiple languages or regions are in scope, read the [International SEO reference](../references/international-seo.md). Audit actual rendered annotations, access and indexed canonical choices.

- Separate language URLs; no mandatory prefix on the default language. Avoid forced location/language redirects that hide alternatives.
- HTML, HTTP and sitemap hreflang are equivalent. Check self-reference, return links, valid codes and absolute destinations. `x-default` is optional. Do not infer that one broken relationship invalidates every variant.
- Distinguish different-language translations from same-language regional duplicates before recommending canonicals. Preserve intentional exclusions.
- Validate sitemap namespaces, alternates and real size; no arbitrary 2K-5K URL cap or mandatory split strategy.
- Review the usefulness and accuracy of localized main content. Do not infer a site-wide penalty from thin locale pages alone.
- Report URL-level evidence, affected relationships and measured language/country visibility; verify framework output rather than assuming version-specific behavior.

---
