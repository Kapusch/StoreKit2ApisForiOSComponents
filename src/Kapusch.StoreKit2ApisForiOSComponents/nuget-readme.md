# Kapusch.StoreKit2.iOS

`Kapusch.StoreKit2.iOS` provides a minimal managed API and native wrapper packaging for StoreKit 2 on iOS.

- Target framework: `net10.0-ios`
- Native wrapper: `kstorekit2.xcframework`
- Native injection: `buildTransitive` `NativeReference`
- Offer metadata: store-formatted current price and optional monthly equivalent for one-year subscriptions
- Offer-code sheet: native StoreKit 2 presentation on iOS 16+
- Recovery: verified unfinished transactions and signed JWS payloads
- Acknowledgement: explicit transaction finishing after app/backend acceptance
