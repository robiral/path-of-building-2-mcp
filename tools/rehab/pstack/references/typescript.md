# TypeScript at the boundary

Start external input as `unknown`. Use the project's schema and inferred type where available. Otherwise narrow by checking actual values. Validate a branded identifier in one constructor or type guard. A cast alone supplies no runtime evidence. Keep ordinary arrays where all operations are total. Require a nonempty tuple at the point that needs a first element.

Use variants when fields depend on each other. For example, a failed load must have a message and a successful load must have data.

```ts
type Load<T> =
  | { kind: "pending" }
  | { kind: "failed"; message: string }
  | { kind: "ready"; value: T }

function label(load: Load<string>): string {
  switch (load.kind) {
    case "pending": return "Loading"
    case "failed": return load.message
    case "ready": return load.value
  }
  const unreachable: never = load
  return unreachable
}
```

Keep the discriminant intact through narrowing. Normalize missing values once at the adapter and preserve meaningful differences between absent, null and zero. Avoid non-null assertions that hide a missing case.

Use the project typecheck. In a scratch example, add a fourth variant and confirm the exhaustive check fails. Separately test malformed runtime payloads and a valid empty string. Static checks alone cannot catch a dishonest decoder.
