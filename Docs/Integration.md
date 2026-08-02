# Integration

Install the package:

- NuGet: `Kapusch.StoreKit2.iOS`

By default, the package injects its native wrapper through `buildTransitive` on iOS targets.

The managed API surface is intentionally small and designed for app-level orchestration.

## Transaction acknowledgement and offer codes

`PurchaseAsync`, `RestoreAsync`, `GetCurrentEntitlementsAsync`, and
`GetUnfinishedTransactionsAsync` expose the verified transaction id and signed
transaction JWS. `Transaction.updates` exposes the same proof through
`StoreKitTransactionUpdate`.

The wrapper does not finish successful purchases or transaction updates
automatically. After the consuming app has verified the JWS and durably
acknowledged the entitlement, call:

```csharp
await client.FinishTransactionAsync(transactionId, cancellationToken);
```

This makes temporary backend or network failures recoverable through
`GetUnfinishedTransactionsAsync`.

On iOS 16 or later, present Apple’s native code-entry sheet with:

```csharp
var result = await client.PresentOfferCodeRedeemSheetAsync(cancellationToken);
```

`Succeeded` means the sheet was presented. Dismissal is not proof of a redeemed
code; observe and verify the resulting transaction instead. Apps supporting
iOS 15 must keep any StoreKit 1 presentation adapter in the app itself; this
StoreKit 2 package does not reference StoreKit 1.

For source-mode usage, see `Docs/SourceMode.md`.
