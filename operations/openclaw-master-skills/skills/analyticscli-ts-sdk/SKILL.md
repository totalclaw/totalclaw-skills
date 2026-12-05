---
name: analyticscli-ts-sdk
description: 在 web、TypeScript、React Native 或 Expo 应用中集成或升级 AnalyticsCLI TypeScript SDK 时使用。
description_en: "Use when integrating or upgrading the AnalyticsCLI TypeScript SDK in web, TypeScript, React Native, or Expo apps."
description_ar: "يُستخدم عند دمج أو ترقية AnalyticsCLI TypeScript SDK في تطبيقات web أو TypeScript أو React Native أو Expo."
description_ms: "Gunakan apabila menyepadukan atau menaik taraf SDK TypeScript AnalyticsCLI dalam aplikasi web, TypeScript, React Native atau Expo."
description_vi: "Dùng khi tích hợp hoặc nâng cấp AnalyticsCLI TypeScript SDK trong ứng dụng web, TypeScript, React Native hoặc Expo."
license: MIT
homepage: https://github.com/wotaso/analyticscli-skills
metadata: {"author":"wotaso","version":"1.6.8","analyticscli-target":"@analyticscli/sdk","analyticscli-supported-range":">=0.1.0-preview.6 <0.2.0","openclaw":{"emoji":"🧩","homepage":"https://github.com/wotaso/analyticscli-skills"}}
---

# AnalyticsCLI TypeScript SDK

## Use This Skill When

- adding AnalyticsCLI analytics to a JS or TS app
- instrumenting onboarding, paywall, purchase, or survey events
- upgrading within the current `@analyticscli/sdk` line
- validating SDK behavior together with `analyticscli`

## Supported Versions

- Skill pack: `1.6.8`
- Target package: `@analyticscli/sdk`
- Supported range: `>=0.1.0-preview.6 <0.2.0`
- If a future SDK major changes APIs or event contracts in incompatible ways, add a sibling skill such as `analyticscli-ts-sdk-v1`

See [Versioning Notes](references/versioning.md).

## Core Rules

- Initialize exactly once near app bootstrap.
- For generated host-app code, prefer `init({ ... })` with explicit identity mode (`identityTrackingMode: 'consent_gated'`).
- `init('<YOUR_APP_KEY>')` shortform is acceptable for quick demos/tests or low-level client-only integrations.
- Keep setup options minimal: `apiKey` is enough for ingest.
- In host apps, use client-safe publishable env names (for example `ANALYTICSCLI_PUBLISHABLE_API_KEY`).
- Do not use `WRITE_KEY` env names in generated host-app snippets (`ANALYTICSCLI_WRITE_KEY`, `EXPO_PUBLIC_ANALYTICSCLI_WRITE_KEY`, etc.).
- `runtimeEnv` is auto-attached. Do not pass a `mode` string.
- `debug` is only a boolean for SDK console logging.
- Do not pass `endpoint` and do not add endpoint env vars in app templates. Use the SDK default collector endpoint.
- For `platform`, do not use framework labels (`react-native`, `expo`).
- Use only canonical platform values (`web`, `ios`, `android`, `mac`, `windows`) or omit the field.
- In React Native/Expo, pass `Platform.OS` directly; the SDK normalizes values like `macos -> mac` and `win32 -> windows`.
- Treat `platform` as runtime family only (`web`/`ios`/`android`/`mac`/`windows`), not as OS version/name.
- Treat `osName` as operating-system label (for example `iOS`, `Android`, `Windows`, `macOS`, `Web`). Prefer always setting/populating `osName`; keep `platform` optional.
- `init(...)`/`new AnalyticsClient(...)` auto-emits one `session_start` event per client instance on SDK mount (`source: sdk_mount`), so host apps do not need manual startup wiring.
- Do not manually emit duplicate `session_start` unless you intentionally also track a separate custom launch event (for example `app_launch`).
- In React Native/Expo, prefer `appVersion` from `expo-application` (`nativeApplicationVersion`); nullable values can be passed directly.
- Do not specify `dedupeOnboardingStepViewsPerSession` in generated host-app code by default; SDK default is `true`. Only set it explicitly when the user requests a different behavior or asks for explicit config.
- Do not specify `dedupeScreenViewsPerSession` in generated host-app code by default; SDK default is `true`. Only set it explicitly when the user requests a different behavior or asks for explicit config.
- Set `screenViewDedupeWindowMs` only when needed for a non-standard navigation stack; otherwise rely on SDK default (`1200` ms).
- Prefer SDK trackers over host-side wrapper utilities. Keep integration code close to call sites.
- Keep event properties stable and query-relevant.
- Avoid direct PII.
- Set `identityTrackingMode` explicitly in generated host-app bootstrap code; use `'consent_gated'` as the default.
- For EU/EEA/UK user traffic, keep `identityTrackingMode: 'consent_gated'` (or `strict`) unless legal counsel approves a different setup.
- `identify` / `setUser` only work when full tracking is enabled (`always_on`, or after full-tracking consent in `consent_gated`).
- Do not force storage adapters in generated bootstrap code by default.
- Avoid top-level `Promise` singletons in app utility files.
- Use neutral file names like `analytics.ts` (not provider-specific names such as `aptabase.ts`).
- Avoid re-exporting `PAYWALL_EVENTS` / `PURCHASE_EVENTS` from host app utility files. Import SDK constants directly when needed, or use `createPaywallTracker(...)`.
- When using `createPaywallTracker(...)`, create one tracker per stable paywall context and reuse it across `shown`/`skip`/purchase calls. Recreate only when defaults change.
- If your paywall provider exposes an offering/paywall identifier, pass it as `offering` in tracker defaults.
  RevenueCat: offering identifier; Adapty: paywall/placement identifier; Superwall: placement/paywall identifier.
- In hosted paywall screens (RevenueCat UI / Adapty / Superwall or custom wrappers around them), do not use generic `track(...)` / `trackEvent(...)` for paywall or purchase milestones.
  Use one memoized `createPaywallTracker(...)` per screen/context and route lifecycle callbacks to tracker methods:
  `shown` (visible), `purchaseStarted`, one terminal event (`purchaseSuccess`/`purchaseFailed`/`purchaseCancel`), and `skip` (dismiss/close/back).
- If multiple paywall screens exist, each screen/context must have its own stable tracker defaults (`source`, `paywallId`, optional `offering`) so events are not mixed across screens.
- Prefer SDK identity helpers (`setUser`, `identify`, `clearUser`) directly instead of wrapping identify logic in host-app boilerplate.
- Do not keep legacy analytics providers or event aliases active in generated host-app code.
- For touched paywall/purchase/onboarding flows, use canonical AnalyticsCLI event names only.
- For generated docs or README snippets, write from tenant developer perspective (`your app`, `your workspace`) and avoid provider-centric phrasing such as `our SaaS`.
- Default to canonical SDK event names at call sites.
- Before generating host-app code, ensure `@analyticscli/sdk` is upgraded to the newest preview in that repo.
- For onboarding instrumentation, use dedicated SDK onboarding APIs instead of generic `track(...)`/`trackEvent(...)`:
  `createOnboardingTracker(...)`, `trackOnboardingEvent(...)`, `trackOnboardingSurveyResponse(...)`,
  plus step helpers (`step(...).view()`, `step(...).complete()`, `step(...).surveyResponse(...)`).
- Use `onboarding:step_view` as the default step progression signal. Treat `onboarding:step_complete` as optional and only emit it when a step has a meaningful completion boundary (for example explicit submit/continue confirmation or async success).
- For survey steps, default to `onboarding:step_view` + `onboarding:survey_response`; avoid unconditional `onboarding:step_complete` unless completion semantics are explicit.
- For onboarding survey events, prefer `trackOnboardingSurveyResponse(...)` (or tracker survey helpers) so SDK sanitization/normalization is preserved.
- To avoid repetitive payloads, create one onboarding tracker with shared flow defaults and use `step(...).surveyResponse(...)` with only survey-specific fields at call sites.
- For React Native / Expo non-onboarding screens, track screen views on focus with `useFocusEffect(...)` and `analytics.screen(...)`.
- For RevenueCat correlation in host apps, keep AnalyticsCLI user identity in sync with the same stable user id used in `Purchases.logIn(...)` (`setUser` on sign-in/session restore, `clearUser` on sign-out).

## Host App Minimalism Guardrails

When this skill writes host-app code, optimize for low boilerplate by default.

- Do not generate a large event translation layer such as `mapEventToCanonical(...)` with many `switch` branches.
- Do not create host-side wrappers around `identify`/`setUser` unless required by an existing app contract.
- Do not add per-call `try/catch` wrappers around every analytics helper unless the user asked for that policy.
- Do not duplicate SDK constants/events in host utility files.
- Prefer direct SDK calls in feature code (`trackPaywallEvent`, tracker helpers, `screen`, `track`) instead of generic proxy helpers.
- Keep a single screen-tracking owner per route boundary (parent layout or screen component, not both).
- If a thin `analytics.ts` is needed, keep it focused to bootstrap + a few shared helpers. Avoid becoming an event-translation layer.

## Hard Fail Patterns

Do not generate these patterns:

- giant `switch`/`if` trees that translate event names
- helpers like `mapEventToCanonical(...)` spanning many event cases
- broad catch-all wrappers around every analytics call
- top-level `Promise<AnalyticsClient | null>` bootstrap patterns
- host-side re-exports of SDK constants/events
- creating a new `createPaywallTracker(...)` instance inside each paywall callback/event helper
- helper wrappers that create a fresh paywall tracker per call (for example `trackPaywallTrackerEvent(...)`)
- hosted paywall screens that only emit `screen(...)` / `trackScreenView(...)` but never emit `paywall:shown`
- paywall/purchase milestones emitted via generic `track(...)` / `trackEvent(...)` although stable paywall context is available
- onboarding step/survey milestones emitted via generic `track(...)` / `trackEvent(...)` although dedicated onboarding APIs are available
- legacy/alias event names for onboarding/paywall/purchase milestones (for example `view_paywall`, `purchase_completed`)
- dual-write analytics emission to preserve old event names/providers
- `apiKey` fallback chains using `*WRITE_KEY*` env variables in host-app code
- duplicate screen tracking for the same route transition from both parent layout and child screen

If such a pattern already exists in the target codebase:
- do not expand it
- prefer reducing it while keeping behavior stable

## Pre-Ship Self-Check

Before finishing, verify the generated integration code meets all checks:

1. bootstrap uses `init({ ... })` (no `initFromEnv(...)`)
2. no explicit `endpoint` env var in host app templates
3. no large event translation layer added
4. SDK APIs used directly at call sites for onboarding/paywall/purchase milestones
5. identity uses SDK methods directly (`identify`/`setUser`/`clearUser`) without extra wrappers
6. `platform` is `web`/`ios`/`android`/`mac`/`windows` or omitted (never framework labels)
7. generated bootstrap sets `identityTrackingMode` explicitly (default `'consent_gated'`)
8. paywall flow reuses a tracker instance per stable paywall context (no per-event tracker re-creation)
9. host-app snippets only use publishable API key env names (no `*WRITE_KEY*` fallback)
10. if provider exposes offering/paywall id, `createPaywallTracker(...)` defaults include `offering`
11. exactly one screen-tracking owner exists per route transition
12. touched onboarding/paywall/purchase call sites emit canonical AnalyticsCLI events only (no legacy aliases, no dual-write)
13. every touched hosted paywall screen emits `paywall:shown` via tracker when shown becomes visible (not only screen-view events)
14. every touched hosted paywall screen maps purchase lifecycle callbacks to tracker methods (`purchaseStarted` + exactly one terminal outcome)
15. every touched paywall dismissal path (close/back/skip) emits tracker `skip(...)`
16. touched onboarding step milestones use dedicated onboarding APIs (tracker step helpers or `trackOnboardingEvent(...)`) instead of generic `track(...)`
17. touched onboarding survey milestones use `trackOnboardingSurveyResponse(...)` (or tracker survey helpers), not ad-hoc generic `track(...)` payloads
18. touched React Native / Expo non-onboarding screens use `useFocusEffect(...)` + `analytics.screen(...)` with one owner per route transition
19. touched onboarding flows do not force `onboarding:step_complete` on every step; default to `onboarding:step_view` and add `step_complete` only where completion semantics are explicit

## Dashboard Credentials Checklist

Before SDK bootstrap, collect the required values from your dashboard:

- Open [dash.analyticscli.com](https://dash.analyticscli.com) and select the target project.
- In **API Keys**, copy the publishable ingest API key for SDK init.
- If you will verify ingestion with CLI, create/copy a CLI `readonly_token` in the same **API Keys** area.
- Optional for CLI verification: set a default project once with `analyticscli projects select` (arrow-key picker), or pass `--project <project_id>` per command.

## Minimal Web Setup

```ts
import { init } from '@analyticscli/sdk';

const analytics = init({
  apiKey: process.env.NEXT_PUBLIC_ANALYTICSCLI_PUBLISHABLE_API_KEY ?? '',
  platform: 'web',
  identityTrackingMode: 'consent_gated', // default
});
```

`init(...)` is preferred for host apps.
Resolve env values in app code and pass `apiKey` explicitly.

## React Native Setup

```ts
import AsyncStorage from '@react-native-async-storage/async-storage';
import * as Application from 'expo-application';
import { Platform } from 'react-native';
import { init } from '@analyticscli/sdk';

const analytics = init({
  apiKey: process.env.EXPO_PUBLIC_ANALYTICSCLI_PUBLISHABLE_API_KEY,
  debug: __DEV__,
  platform: Platform.OS,
  appVersion: Application.nativeApplicationVersion,
  identityTrackingMode: 'consent_gated', // default
  storage: AsyncStorage, // optional for RN if you want persistent IDs after consent
});
```

Consent gate for full tracking:

```ts
// user accepts full tracking
analytics.setFullTrackingConsent(true);

// user declines full tracking (strict analytics can continue)
analytics.setFullTrackingConsent(false);
```

There is no "do not start yet" init flag. Tracking starts on `init(...)`; `ready()` (or `initAsync(...)`) is only for explicitly blocking first-flow logic until async storage hydration is done.

## React Native Screen Tracking Pattern (Non-Onboarding)

Use `useFocusEffect(...)` for non-onboarding screens so screen views fire on route focus and not only on mount:

```ts
import { useFocusEffect } from '@react-navigation/native';
import { useCallback } from 'react';
import { analytics } from '@/utils/analytics';

export function SettingsScreen() {
  useFocusEffect(
    useCallback(() => {
      analytics.screen('settings', {
        screen_class: 'SettingsScreen',
        source: 'tabs',
      });
    }, []),
  );

  return null;
}
```

Notes:
- Keep exactly one screen-tracking owner per route transition.
- Do not emit duplicate screen events from both parent layout and child screen.
- For onboarding steps, do not replace onboarding milestone events with screen events.

## Integration Depth Checklist

The integration should cover more than SDK bootstrap:

1. onboarding flow boundaries and step progression
2. paywall exposure, skip, purchase start, success, fail, cancel
3. screen views for core routes/screens
4. key product actions tied to user value (for example: first calibration complete, first result generated, export/share, restore purchases)
5. stable context properties (`appVersion`, `platform`, `source`, flow identifiers)
6. if using RevenueCat, correlate client-side paywall/purchase intent with server-side subscription lifecycle updates

## RevenueCat + Analytics Sync (Trials & Subscriptions)

You can include trial/purchase/cancel lifecycle data inside user flows, but "perfectly synced in real time"
is not realistic because app callbacks, store billing events, retries, and webhook delivery are eventually consistent.

Use this pattern for near-lossless correlation:

1. **Single identity key across both systems**
   - Use the same stable app user id for RevenueCat `appUserID` and AnalyticsCLI `analytics.setUser(...)` (or `setUser(...)` on raw client).
   - Do not rely on anonymous ids alone for subscription lifecycle analysis.
2. **Dual event streams**
   - Client stream (SDK): paywall and purchase journey intent (`paywall:shown`, `purchase:started`, `purchase:success`/`failed`/`cancel`).
   - Server stream (RevenueCat webhook): authoritative billing lifecycle changes (trial started, trial cancelled, renewal, subscription cancelled/expired, billing issue).
3. **Correlation keys on every relevant event**
   - Always include stable keys when available: `userId`, `offering`, `paywallId`, `packageId`, `entitlementKey`.
   - For webhook-derived events, also include RevenueCat identifiers from payload (`rcEventId`, `rcEventType`, original transaction/subscription ids, environment/store).
4. **Webhook idempotency is mandatory**
   - Deduplicate webhook ingestion by RevenueCat event id before emitting analytics events.
   - Replays/retries must not create duplicate cancellation or renewal events.
5. **Model cancellation reasons explicitly**
   - Persist store/webhook cancellation reason fields when provided (or `unknown`).
   - Cancellation can happen outside the app; only webhook ingestion gives reliable coverage.

Recommended custom lifecycle events (in addition to canonical `purchase:*` journey events):
- `billing:trial_started`
- `billing:trial_cancelled`
- `billing:trial_converted`
- `billing:subscription_renewed`
- `billing:subscription_cancelled`
- `billing:subscription_expired`
- `billing:billing_issue`

This split lets funnels answer both questions:
- **Journey intent:** "what users did in-app before purchase/cancel"
- **Billing truth:** "what subscription state changed in the store/backend"

## Instrumentation Rules

- Use `createOnboardingTracker(...)` for onboarding flows.
- For onboarding steps in touched flows, prefer `createOnboardingTracker(...).step(...).view()/complete()` over generic `track(...)`.
- For low-noise step funnels, use `view()` as baseline and call `complete()` only on steps with explicit completion semantics.
- For onboarding surveys in touched flows, prefer `trackOnboardingSurveyResponse(...)` or tracker survey helpers over generic `track(...)`.
- For survey steps, default to `view()` + `surveyResponse(...)`; emit `complete()` only when the host flow has a real completion boundary.
- Prefer tracker defaults for repeated fields in onboarding/survey flows; avoid re-sending unchanged flow metadata at every call site.
- For React Native / Expo non-onboarding screens, use `useFocusEffect(...)` to call `analytics.screen(...)` on focus.
- Use `createPaywallTracker(...)` when paywall context is stable in a flow (`source`, `paywallId`, experiment variant).
- Keep `createPaywallTracker(...)` instance lifetime aligned to one stable paywall context (for example one screen flow); do not create a new tracker for every paywall event.
- Include `offering` in paywall tracker defaults when available from provider metadata (RevenueCat/Adapty/Superwall).
- Use `trackPaywallEvent(...)` for one-off paywall and purchase milestones.
- Hosted paywall callback mapping is mandatory for touched flows:
  - paywall visible callback -> `paywallTracker.shown(...)`
  - purchase started callback -> `paywallTracker.purchaseStarted(...)`
  - purchase success callback -> `paywallTracker.purchaseSuccess(...)`
  - purchase cancelled callback -> `paywallTracker.purchaseCancel(...)`
  - purchase error callback -> `paywallTracker.purchaseFailed(...)`
  - close/back/dismiss callback -> `paywallTracker.skip(...)`
- Use canonical event names from `ONBOARDING_EVENTS`, `PAYWALL_EVENTS`, and `PURCHASE_EVENTS`.
- Keep `onboardingFlowId`, `onboardingFlowVersion`, `paywallId`, `source`, and `appVersion` stable.
- The SDK built-in dedupe covers `onboarding:step_view` (`dedupeOnboardingStepViewsPerSession: true`, default), immediate duplicate `screen(...)` calls (`dedupeScreenViewsPerSession: true`, default; window `screenViewDedupeWindowMs`, default `1200` ms), and immediate overlap between onboarding `screen:*` and `onboarding:step_view` for the same step (`dedupeOnboardingScreenStepViewOverlapsPerSession: true`, default).
- Prevent duplicate tracking for the same user action across nested layouts/components.
- Use a single tracking owner per route or lifecycle boundary; if multiple hooks can fire, gate with a session-local idempotency key.
- For each paywall attempt, emit each milestone once (`paywall:shown`, `purchase:started`, and one terminal event: `purchase:cancel` or `purchase:failed` or `purchase:success`).

## No-Legacy Policy

For pre-production integrations, do not preserve legacy compatibility by default:

1. Remove legacy analytics providers from touched flows instead of dual-writing.
2. Replace legacy/alias milestone names with canonical AnalyticsCLI events in the same change.
3. Prefer dedicated SDK helpers (`createOnboardingTracker(...)`, `trackOnboardingSurveyResponse(...)`, `createPaywallTracker(...)`) over ad-hoc generic tracking wrappers.

## Validation Loop

After integration or upgrade, verify ingestion with stable CLI checks:

```bash
analyticscli schema events
analyticscli goal-completion --start onboarding:start --complete onboarding:complete --last 30d
analyticscli get onboarding-journey --last 30d --format text
```

## References

- [Onboarding And Paywall Contract](references/onboarding-paywall.md)
- [Minimal Host Template](references/minimal-host-template.md)
- [Storage Options](references/storage.md)
- [Versioning Notes](references/versioning.md)

---

## 中文说明

# AnalyticsCLI TypeScript SDK

## 何时使用本 Skill

- 向 JS 或 TS 应用添加 AnalyticsCLI 分析
- 对 onboarding、paywall、purchase 或 survey 事件进行埋点
- 在当前 `@analyticscli/sdk` 版本线内升级
- 与 `analyticscli` 一起验证 SDK 行为

## 支持的版本

- Skill 包：`1.6.8`
- 目标包：`@analyticscli/sdk`
- 支持范围：`>=0.1.0-preview.6 <0.2.0`
- 如果未来某个 SDK 大版本以不兼容的方式更改了 API 或事件契约，请添加一个同级 skill，例如 `analyticscli-ts-sdk-v1`

参见 [Versioning Notes](references/versioning.md)。

## 核心规则

- 在应用启动附近只初始化一次。
- 对于生成的宿主应用代码，优先使用带有显式身份模式的 `init({ ... })`（`identityTrackingMode: 'consent_gated'`）。
- `init('<YOUR_APP_KEY>')` 简写形式可用于快速演示/测试或低层级的纯客户端集成。
- 保持 setup 选项最小化：`apiKey` 足以用于 ingest。
- 在宿主应用中，使用客户端安全的可发布 env 名称（例如 `ANALYTICSCLI_PUBLISHABLE_API_KEY`）。
- 不要在生成的宿主应用代码片段中使用 `WRITE_KEY` env 名称（`ANALYTICSCLI_WRITE_KEY`、`EXPO_PUBLIC_ANALYTICSCLI_WRITE_KEY` 等）。
- `runtimeEnv` 会自动附加。不要传入 `mode` 字符串。
- `debug` 仅是用于 SDK 控制台日志的布尔值。
- 不要传入 `endpoint`，也不要在应用模板中添加 endpoint 环境变量。使用 SDK 默认的 collector endpoint。
- 对于 `platform`，不要使用框架标签（`react-native`、`expo`）。
- 仅使用规范的 platform 值（`web`、`ios`、`android`、`mac`、`windows`）或省略该字段。
- 在 React Native/Expo 中，直接传入 `Platform.OS`；SDK 会将 `macos -> mac` 和 `win32 -> windows` 之类的值规范化。
- 将 `platform` 仅视为运行时家族（`web`/`ios`/`android`/`mac`/`windows`），而非 OS 版本/名称。
- 将 `osName` 视为操作系统标签（例如 `iOS`、`Android`、`Windows`、`macOS`、`Web`）。优先始终设置/填充 `osName`；保持 `platform` 可选。
- `init(...)`/`new AnalyticsClient(...)` 会在 SDK 挂载时为每个客户端实例自动发出一个 `session_start` 事件（`source: sdk_mount`），因此宿主应用无需手动接入启动逻辑。
- 不要手动发出重复的 `session_start`，除非你有意同时追踪一个单独的自定义启动事件（例如 `app_launch`）。
- 在 React Native/Expo 中，优先使用来自 `expo-application` 的 `appVersion`（`nativeApplicationVersion`）；可空值可直接传入。
- 默认不要在生成的宿主应用代码中指定 `dedupeOnboardingStepViewsPerSession`；SDK 默认值为 `true`。仅当用户要求不同行为或要求显式配置时才显式设置。
- 默认不要在生成的宿主应用代码中指定 `dedupeScreenViewsPerSession`；SDK 默认值为 `true`。仅当用户要求不同行为或要求显式配置时才显式设置。
- 仅在非标准导航栈需要时才设置 `screenViewDedupeWindowMs`；否则依赖 SDK 默认值（`1200` ms）。
- 优先使用 SDK trackers 而非宿主端封装工具。让集成代码靠近调用点。
- 保持事件属性稳定且与查询相关。
- 避免直接的 PII。
- 在生成的宿主应用启动代码中显式设置 `identityTrackingMode`；以 `'consent_gated'` 为默认值。
- 对于 EU/EEA/UK 的用户流量，保持 `identityTrackingMode: 'consent_gated'`（或 `strict`），除非法务批准了不同的配置。
- `identify` / `setUser` 仅在启用完整追踪时生效（`always_on`，或在 `consent_gated` 中获得完整追踪同意后）。
- 默认不要在生成的启动代码中强制指定 storage adapters。
- 避免在应用工具文件中出现顶层 `Promise` 单例。
- 使用中性的文件名，如 `analytics.ts`（而非提供商专属名称如 `aptabase.ts`）。
- 避免从宿主应用工具文件中重新导出 `PAYWALL_EVENTS` / `PURCHASE_EVENTS`。需要时直接导入 SDK 常量，或使用 `createPaywallTracker(...)`。
- 使用 `createPaywallTracker(...)` 时，为每个稳定的 paywall 上下文创建一个 tracker，并在 `shown`/`skip`/purchase 调用之间复用它。仅在默认值改变时才重新创建。
- 如果你的 paywall 提供商暴露了 offering/paywall 标识符，将其作为 `offering` 传入 tracker 默认值。
  RevenueCat：offering 标识符；Adapty：paywall/placement 标识符；Superwall：placement/paywall 标识符。
- 在托管 paywall 屏幕（RevenueCat UI / Adapty / Superwall 或其自定义封装）中，不要为 paywall 或 purchase 里程碑使用通用的 `track(...)` / `trackEvent(...)`。
  每个屏幕/上下文使用一个 memoized 的 `createPaywallTracker(...)`，并将生命周期回调路由到 tracker 方法：
  `shown`（可见）、`purchaseStarted`、一个终结事件（`purchaseSuccess`/`purchaseFailed`/`purchaseCancel`），以及 `skip`（dismiss/close/back）。
- 如果存在多个 paywall 屏幕，每个屏幕/上下文必须拥有自己稳定的 tracker 默认值（`source`、`paywallId`、可选的 `offering`），以免事件在屏幕之间混淆。
- 优先直接使用 SDK 身份辅助方法（`setUser`、`identify`、`clearUser`），而不是将 identify 逻辑封装进宿主应用样板代码。
- 不要在生成的宿主应用代码中保留遗留分析提供商或事件别名处于激活状态。
- 对于触及的 paywall/purchase/onboarding 流程，仅使用规范的 AnalyticsCLI 事件名。
- 对于生成的文档或 README 片段，从租户开发者视角书写（`your app`、`your workspace`），避免以提供商为中心的措辞如 `our SaaS`。
- 在调用点默认使用规范的 SDK 事件名。
- 在生成宿主应用代码之前，确保该仓库中的 `@analyticscli/sdk` 已升级到最新 preview。
- 对于 onboarding 埋点，使用专用的 SDK onboarding API，而非通用的 `track(...)`/`trackEvent(...)`：
  `createOnboardingTracker(...)`、`trackOnboardingEvent(...)`、`trackOnboardingSurveyResponse(...)`，
  以及 step 辅助方法（`step(...).view()`、`step(...).complete()`、`step(...).surveyResponse(...)`）。
- 使用 `onboarding:step_view` 作为默认的步骤推进信号。将 `onboarding:step_complete` 视为可选，仅在某个步骤有有意义的完成边界时才发出（例如明确的提交/继续确认或异步成功）。
- 对于 survey 步骤，默认使用 `onboarding:step_view` + `onboarding:survey_response`；除非完成语义明确，否则避免无条件的 `onboarding:step_complete`。
- 对于 onboarding survey 事件，优先使用 `trackOnboardingSurveyResponse(...)`（或 tracker 的 survey 辅助方法），以保留 SDK 的 sanitization/normalization。
- 为避免重复负载，创建一个带有共享 flow 默认值的 onboarding tracker，并在调用点用 `step(...).surveyResponse(...)` 仅传入 survey 专属字段。
- 对于 React Native / Expo 的非 onboarding 屏幕，使用 `useFocusEffect(...)` 和 `analytics.screen(...)` 在 focus 时追踪屏幕浏览。
- 为了在宿主应用中与 RevenueCat 关联，保持 AnalyticsCLI 用户身份与 `Purchases.logIn(...)` 中使用的同一稳定用户 id 同步（登录/会话恢复时 `setUser`，登出时 `clearUser`）。

## 宿主应用极简护栏

当本 skill 编写宿主应用代码时，默认优化为低样板。

- 不要生成大型事件转换层，例如带有许多 `switch` 分支的 `mapEventToCanonical(...)`。
- 不要在 `identify`/`setUser` 周围创建宿主端封装，除非现有应用契约要求如此。
- 不要在每个分析辅助方法周围添加每次调用的 `try/catch` 封装，除非用户要求该策略。
- 不要在宿主工具文件中重复 SDK 常量/事件。
- 优先在功能代码中直接调用 SDK（`trackPaywallEvent`、tracker 辅助方法、`screen`、`track`），而非通用代理辅助方法。
- 每个路由边界（父级 layout 或屏幕组件，而非两者）保持单一的屏幕追踪所有者。
- 如果需要一个轻量的 `analytics.ts`，保持其聚焦于启动 + 少数共享辅助方法。避免使其变成事件转换层。

## 硬失败模式

不要生成这些模式：

- 用于转换事件名的庞大 `switch`/`if` 树
- 像 `mapEventToCanonical(...)` 这样横跨众多事件情形的辅助方法
- 围绕每个分析调用的宽泛 catch-all 封装
- 顶层 `Promise<AnalyticsClient | null>` 启动模式
- 宿主端对 SDK 常量/事件的重新导出
- 在每个 paywall 回调/事件辅助方法内部创建新的 `createPaywallTracker(...)` 实例
- 每次调用都创建全新 paywall tracker 的辅助封装（例如 `trackPaywallTrackerEvent(...)`）
- 仅发出 `screen(...)` / `trackScreenView(...)` 而从不发出 `paywall:shown` 的托管 paywall 屏幕
- 在已有稳定 paywall 上下文的情况下，仍通过通用 `track(...)` / `trackEvent(...)` 发出 paywall/purchase 里程碑
- 在已有专用 onboarding API 的情况下，仍通过通用 `track(...)` / `trackEvent(...)` 发出 onboarding step/survey 里程碑
- 用于 onboarding/paywall/purchase 里程碑的遗留/别名事件名（例如 `view_paywall`、`purchase_completed`）
- 为保留旧事件名/提供商而进行的双写分析发送
- 在宿主应用代码中使用 `*WRITE_KEY*` env 变量的 `apiKey` 回退链
- 在同一路由转换中，从父级 layout 和子级屏幕重复追踪屏幕

如果目标代码库中已存在此类模式：
- 不要扩展它
- 优先在保持行为稳定的前提下减少它

## 发布前自检

完成前，验证生成的集成代码满足所有检查项：

1. 启动使用 `init({ ... })`（不使用 `initFromEnv(...)`）
2. 宿主应用模板中没有显式的 `endpoint` env 变量
3. 没有添加大型事件转换层
4. 在 onboarding/paywall/purchase 里程碑的调用点直接使用 SDK API
5. 身份直接使用 SDK 方法（`identify`/`setUser`/`clearUser`），无额外封装
6. `platform` 为 `web`/`ios`/`android`/`mac`/`windows` 或被省略（绝不使用框架标签）
7. 生成的启动代码显式设置 `identityTrackingMode`（默认 `'consent_gated'`）
8. paywall 流程在每个稳定 paywall 上下文中复用一个 tracker 实例（不为每个事件重建 tracker）
9. 宿主应用片段仅使用可发布 API key env 名称（无 `*WRITE_KEY*` 回退）
10. 如果提供商暴露 offering/paywall id，`createPaywallTracker(...)` 默认值包含 `offering`
11. 每个路由转换恰好存在一个屏幕追踪所有者
12. 触及的 onboarding/paywall/purchase 调用点仅发出规范的 AnalyticsCLI 事件（无遗留别名，无双写）
13. 每个触及的托管 paywall 屏幕在 shown 变为可见时通过 tracker 发出 `paywall:shown`（不仅是 screen-view 事件）
14. 每个触及的托管 paywall 屏幕将 purchase 生命周期回调映射到 tracker 方法（`purchaseStarted` + 恰好一个终结结果）
15. 每个触及的 paywall 关闭路径（close/back/skip）发出 tracker 的 `skip(...)`
16. 触及的 onboarding step 里程碑使用专用的 onboarding API（tracker step 辅助方法或 `trackOnboardingEvent(...)`），而非通用 `track(...)`
17. 触及的 onboarding survey 里程碑使用 `trackOnboardingSurveyResponse(...)`（或 tracker survey 辅助方法），而非临时的通用 `track(...)` 负载
18. 触及的 React Native / Expo 非 onboarding 屏幕使用 `useFocusEffect(...)` + `analytics.screen(...)`，每个路由转换一个所有者
19. 触及的 onboarding 流程不在每个步骤强制 `onboarding:step_complete`；默认 `onboarding:step_view`，仅在完成语义明确处添加 `step_complete`

## Dashboard 凭据清单

在 SDK 启动前，从你的 dashboard 收集所需的值：

- 打开 [dash.analyticscli.com](https://dash.analyticscli.com) 并选择目标项目。
- 在 **API Keys** 中，复制用于 SDK init 的可发布 ingest API key。
- 如果你将用 CLI 验证 ingestion，在同一 **API Keys** 区域创建/复制一个 CLI `readonly_token`。
- CLI 验证可选项：用 `analyticscli projects select`（方向键选择器）设置一次默认项目，或在每个命令中传入 `--project <project_id>`。

## 最小 Web 设置

```ts
import { init } from '@analyticscli/sdk';

const analytics = init({
  apiKey: process.env.NEXT_PUBLIC_ANALYTICSCLI_PUBLISHABLE_API_KEY ?? '',
  platform: 'web',
  identityTrackingMode: 'consent_gated', // default
});
```

对于宿主应用，优先使用 `init(...)`。
在应用代码中解析 env 值并显式传入 `apiKey`。

## React Native 设置

```ts
import AsyncStorage from '@react-native-async-storage/async-storage';
import * as Application from 'expo-application';
import { Platform } from 'react-native';
import { init } from '@analyticscli/sdk';

const analytics = init({
  apiKey: process.env.EXPO_PUBLIC_ANALYTICSCLI_PUBLISHABLE_API_KEY,
  debug: __DEV__,
  platform: Platform.OS,
  appVersion: Application.nativeApplicationVersion,
  identityTrackingMode: 'consent_gated', // default
  storage: AsyncStorage, // optional for RN if you want persistent IDs after consent
});
```

完整追踪的同意门：

```ts
// user accepts full tracking
analytics.setFullTrackingConsent(true);

// user declines full tracking (strict analytics can continue)
analytics.setFullTrackingConsent(false);
```

没有"先不要启动"的 init 标志。追踪在 `init(...)` 时开始；`ready()`（或 `initAsync(...)`）仅用于在异步 storage 水合完成前显式阻塞首次流程逻辑。

## React Native 屏幕追踪模式（非 onboarding）

对于非 onboarding 屏幕使用 `useFocusEffect(...)`，使屏幕浏览在路由 focus 时触发，而不仅是在 mount 时：

```ts
import { useFocusEffect } from '@react-navigation/native';
import { useCallback } from 'react';
import { analytics } from '@/utils/analytics';

export function SettingsScreen() {
  useFocusEffect(
    useCallback(() => {
      analytics.screen('settings', {
        screen_class: 'SettingsScreen',
        source: 'tabs',
      });
    }, []),
  );

  return null;
}
```

注意事项：
- 每个路由转换恰好保持一个屏幕追踪所有者。
- 不要从父级 layout 和子级屏幕重复发出屏幕事件。
- 对于 onboarding 步骤，不要用屏幕事件替换 onboarding 里程碑事件。

## 集成深度清单

集成应覆盖的范围不止 SDK 启动：

1. onboarding 流程边界与步骤推进
2. paywall 曝光、skip、purchase 启动、成功、失败、取消
3. 核心路由/屏幕的屏幕浏览
4. 与用户价值相关的关键产品操作（例如：首次校准完成、首次生成结果、export/share、restore purchases）
5. 稳定的上下文属性（`appVersion`、`platform`、`source`、flow 标识符）
6. 如果使用 RevenueCat，将客户端的 paywall/purchase 意图与服务端的订阅生命周期更新关联

## RevenueCat + 分析同步（试用与订阅）

你可以将 trial/purchase/cancel 生命周期数据纳入用户流程，但"实时完美同步"并不现实，
因为应用回调、商店计费事件、重试和 webhook 投递都是最终一致的。

使用此模式实现近乎无损的关联：

1. **跨两个系统的单一身份键**
   - 对 RevenueCat `appUserID` 和 AnalyticsCLI `analytics.setUser(...)`（或原始 client 上的 `setUser(...)`）使用同一稳定的应用用户 id。
   - 不要仅依赖匿名 id 进行订阅生命周期分析。
2. **双事件流**
   - 客户端流（SDK）：paywall 和 purchase 旅程意图（`paywall:shown`、`purchase:started`、`purchase:success`/`failed`/`cancel`）。
   - 服务端流（RevenueCat webhook）：权威的计费生命周期变更（trial started、trial cancelled、renewal、subscription cancelled/expired、billing issue）。
3. **每个相关事件上的关联键**
   - 在可用时始终包含稳定键：`userId`、`offering`、`paywallId`、`packageId`、`entitlementKey`。
   - 对于 webhook 派生的事件，还要包含来自 payload 的 RevenueCat 标识符（`rcEventId`、`rcEventType`、original transaction/subscription ids、environment/store）。
4. **webhook 幂等性是强制的**
   - 在发出分析事件前，按 RevenueCat event id 对 webhook ingestion 去重。
   - 重放/重试不得创建重复的取消或续订事件。
5. **显式建模取消原因**
   - 在提供时持久化 store/webhook 的取消原因字段（或 `unknown`）。
   - 取消可能发生在应用之外；只有 webhook ingestion 才能提供可靠覆盖。

推荐的自定义生命周期事件（在规范的 `purchase:*` 旅程事件之外）：
- `billing:trial_started`
- `billing:trial_cancelled`
- `billing:trial_converted`
- `billing:subscription_renewed`
- `billing:subscription_cancelled`
- `billing:subscription_expired`
- `billing:billing_issue`

这种拆分让漏斗能同时回答两个问题：
- **旅程意图：** "用户在购买/取消前在应用内做了什么"
- **计费真相：** "商店/后端中订阅状态发生了什么变化"

## 埋点规则

- 对 onboarding 流程使用 `createOnboardingTracker(...)`。
- 对触及流程中的 onboarding 步骤，优先使用 `createOnboardingTracker(...).step(...).view()/complete()` 而非通用 `track(...)`。
- 对于低噪声的步骤漏斗，以 `view()` 为基线，仅在具有显式完成语义的步骤上调用 `complete()`。
- 对触及流程中的 onboarding survey，优先使用 `trackOnboardingSurveyResponse(...)` 或 tracker survey 辅助方法而非通用 `track(...)`。
- 对于 survey 步骤，默认使用 `view()` + `surveyResponse(...)`；仅当宿主流程有真实完成边界时才发出 `complete()`。
- 对 onboarding/survey 流程中重复的字段优先使用 tracker 默认值；避免在每个调用点重发未变更的 flow 元数据。
- 对于 React Native / Expo 的非 onboarding 屏幕，使用 `useFocusEffect(...)` 在 focus 时调用 `analytics.screen(...)`。
- 当流程中 paywall 上下文稳定时（`source`、`paywallId`、experiment variant），使用 `createPaywallTracker(...)`。
- 让 `createPaywallTracker(...)` 实例的生命周期与一个稳定的 paywall 上下文对齐（例如一个屏幕流程）；不要为每个 paywall 事件创建新的 tracker。
- 当提供商元数据可用时（RevenueCat/Adapty/Superwall），在 paywall tracker 默认值中包含 `offering`。
- 对一次性的 paywall 和 purchase 里程碑使用 `trackPaywallEvent(...)`。
- 触及流程中托管 paywall 的回调映射是强制的：
  - paywall 可见回调 -> `paywallTracker.shown(...)`
  - purchase started 回调 -> `paywallTracker.purchaseStarted(...)`
  - purchase success 回调 -> `paywallTracker.purchaseSuccess(...)`
  - purchase cancelled 回调 -> `paywallTracker.purchaseCancel(...)`
  - purchase error 回调 -> `paywallTracker.purchaseFailed(...)`
  - close/back/dismiss 回调 -> `paywallTracker.skip(...)`
- 使用来自 `ONBOARDING_EVENTS`、`PAYWALL_EVENTS` 和 `PURCHASE_EVENTS` 的规范事件名。
- 保持 `onboardingFlowId`、`onboardingFlowVersion`、`paywallId`、`source` 和 `appVersion` 稳定。
- SDK 内置去重覆盖 `onboarding:step_view`（`dedupeOnboardingStepViewsPerSession: true`，默认）、立即重复的 `screen(...)` 调用（`dedupeScreenViewsPerSession: true`，默认；窗口 `screenViewDedupeWindowMs`，默认 `1200` ms），以及同一步骤的 onboarding `screen:*` 与 `onboarding:step_view` 之间的立即重叠（`dedupeOnboardingScreenStepViewOverlapsPerSession: true`，默认）。
- 防止在嵌套 layout/组件之间对同一用户操作重复追踪。
- 每个路由或生命周期边界使用单一追踪所有者；如果多个 hook 可能触发，用 session 本地的幂等键加以限制。
- 对于每次 paywall 尝试，每个里程碑发出一次（`paywall:shown`、`purchase:started`，以及一个终结事件：`purchase:cancel` 或 `purchase:failed` 或 `purchase:success`）。

## 无遗留策略

对于预生产集成，默认不要为保留遗留兼容性而妥协：

1. 从触及的流程中移除遗留分析提供商，而非双写。
2. 在同一次变更中，用规范的 AnalyticsCLI 事件替换遗留/别名里程碑名。
3. 优先使用专用的 SDK 辅助方法（`createOnboardingTracker(...)`、`trackOnboardingSurveyResponse(...)`、`createPaywallTracker(...)`），而非临时的通用追踪封装。

## 验证循环

集成或升级后，用稳定的 CLI 检查验证 ingestion：

```bash
analyticscli schema events
analyticscli goal-completion --start onboarding:start --complete onboarding:complete --last 30d
analyticscli get onboarding-journey --last 30d --format text
```

## References

- [Onboarding And Paywall Contract](references/onboarding-paywall.md)
- [Minimal Host Template](references/minimal-host-template.md)
- [Storage Options](references/storage.md)
- [Versioning Notes](references/versioning.md)
