---
name: Expo UI Jetpack Compose
description: "`@expo/ui/jetpack-compose` 包允许您在应用程序中使用 Jetpack Compose 视图和修饰符。"
description_en: "The `@expo/ui/jetpack-compose` package allows you to use Jetpack Compose views and modifiers in your application."
description_ar: "تتيح لك الحزمة `@expo/ui/jetpack-compose` استخدام طرق العرض والمعدلات الخاصة بـ Jetpack Compose في تطبيقك."
description_ms: "Pakej `@expo/ui/jetpack-compose` membolehkan anda menggunakan paparan dan pengubah suai Jetpack Compose dalam aplikasi anda."
description_vi: "Gói `@expo/ui/jetpack-compose` cho phép bạn sử dụng chế độ xem và bổ ngữ Jetpack Compose trong ứng dụng."

---

> The instructions in this skill apply to SDK 55 only. For other SDK versions, refer to the Expo UI Jetpack Compose docs for that version for the most accurate information.

## Installation

```bash
npx expo install @expo/ui
```

A native rebuild is required after installation (`npx expo run:android`).

## Instructions

- Expo UI's API mirrors Jetpack Compose's API. Use Jetpack Compose and Material Design 3 knowledge to decide which components or modifiers to use.
- Components are imported from `@expo/ui/jetpack-compose`, modifiers from `@expo/ui/jetpack-compose/modifiers`.
- When about to use a component, fetch its docs to confirm the API - https://docs.expo.dev/versions/v55.0.0/sdk/ui/jetpack-compose/{component-name}/index.md
- When unsure about a modifier's API, refer to the docs - https://docs.expo.dev/versions/v55.0.0/sdk/ui/jetpack-compose/modifiers/index.md
- Every Jetpack Compose tree must be wrapped in `Host`. Example:

```jsx
import { Host, Column, Button, Text } from "@expo/ui/jetpack-compose";
import { fillMaxWidth, paddingAll } from "@expo/ui/jetpack-compose/modifiers";

<Host matchContents>
  <Column verticalArrangement={{ spacedBy: 8 }} modifiers={[fillMaxWidth(), paddingAll(16)]}>
    <Text style={{ typography: "titleLarge" }}>Hello</Text>
    <Button onPress={() => alert("Pressed!")}>Press me</Button>
  </Column>
</Host>;
```
