# 03. React.js, Next.js, React Native, Expo & Testing (Jest/Playwright) — 20-Yr Interviewer Q&A

---

## 1. React.js Internals & Performance

### Q1. "Explain Virtual DOM, Reconciliation, Fiber, and why `key={index}` breaks lists."
- **Fiber** breaks rendering into interruptible units of work so React 18+ concurrent features (`useTransition`, `Suspense`) don't freeze user input.
- **Reconciliation** compares element `type` and `key` across renders. Using array `index` as `key` when items are inserted/deleted/reordered shifts keys, causing React to **reuse stale component state (like input text or checkboxes) on the wrong item**! Always use stable database IDs.

### Q2. "`useEffect` stale closure & cleanup traps — how do you avoid infinite loops and race conditions?"
- Returning a cleanup function (`let cancelled = false; ... return () => { cancelled = true; }` or `AbortController.abort()`) prevents stale earlier network responses from overwriting newer search results!
- Putting object/function literals created inline into dependency arrays triggers infinite re-runs — memoize with `useCallback`/`useMemo` only when referential identity actually matters (or hoist pure helpers outside the component).

### Q3. "Controlled vs Uncontrolled components, Context performance pitfall?"
- Every consumer of a React `Context` re-renders whenever the `value` reference changes. Split high-frequency state (e.g. form inputs / timers) from low-frequency state (auth user/theme), or use Zustand/Redux selectors.

---

## 2. Next.js & Webpack / TailwindCSS

### Q4. "Compare CSR, SSR, SSG, ISR, and React Server Components (RSC) in Next.js."
- **CSR**: Browser downloads empty shell + JS bundle -> fetches API (poor SEO, slower FCP).
- **SSR**: Server renders HTML per request (fresh dynamic data, higher server CPU).
- **SSG / ISR**: Pre-built static HTML at build time, optionally revalidated in background every `N` seconds (`revalidate: 60`) — great for temple listings/catalog pages!
- **RSC (App Router)**: Server Components execute **only on the server** (zero client JS shipped for those components; direct DB access), while `'use client'` marks interactive islands.

### Q5. "You fixed Webpack/workflow bottlenecks at MilestoneOS. How do you debug and shrink a slow frontend bundle?"
- Analyze bundle with `webpack-bundle-analyzer` / Next bundle analyzer -> replace heavy libraries (`moment` -> `date-fns`/native `Intl`), enable **code splitting / dynamic `import()`** on heavy modals/charts, and ensure **tree-shaking** works (ESM imports `import { debounce } from 'lodash-es'`, not full `lodash`).
- **TailwindCSS**: Scans source files via JIT at build time to emit only used utility classes (~5–15 KB gzipped CSS!).

---

## 3. React Native & Expo (Sarvdevsthanam App)

### Q6. "Explain React Native's Old Bridge vs New Architecture (JSI, Fabric, TurboModules) & Hermes."
- **Old Bridge**: Serialized JSON messages asynchronously across JS thread <-> Native thread -> bottleneck on 60fps animations/gestures.
- **New Architecture (JSI)**: C++ JavaScript Interface lets JS hold direct host-object references and invoke native methods synchronously with zero JSON serialization; **Fabric** modernizes UI rendering; **TurboModules** lazy-load native modules.
- **Hermes**: Ahead-of-time bytecode engine built by Meta reducing app startup time (TTI) and RAM usage on Android/iOS.

### Q7. "How do you optimize a sluggish `FlatList` in React Native?"
- Always set `keyExtractor`, `removeClippedSubviews`, `windowSize`, `initialNumToRender`, `getItemLayout` (when row height is fixed, avoids async measurement!), memoize row items (`React.memo`), or switch to Shopify's **`FlashList`** for cell recycling.
- **Expo**: Managed vs Bare workflow (`expo-dev-client`, EAS Build, OTA updates via `expo-updates` for JS-only bugfixes without waiting days for App Store review!).

---

## 4. Testing: Jest & Playwright

### Q8. "Explain the Testing Pyramid, Jest mocking pitfalls, and Playwright `@smoke` E2E best practices."
- **Jest**: Unit + service integration tests (fast, mocked external boundaries like Razorpay/STORJ). Pitfall: over-mocking internal helpers tests your mocks instead of real logic!
- **Playwright**: Tests real browser flows end-to-end (`@smoke` tag for critical login -> booking -> payment-mock flow).
  - Never use hardcoded `page.waitForTimeout(3000)` (flaky!). Use Playwright's **auto-waiting web-first assertions** (`await expect(locator).toBeVisible()`) and resilient `getByRole` / `data-testid` selectors.
