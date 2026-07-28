# StoreKit2ApisForiOSComponents

Public OSS repository that packages a StoreKit 2 iOS interop wrapper into a consumable .NET NuGet.

## Package

- NuGet ID: `Kapusch.StoreKit2.iOS`

## What this repo ships

A NuGet package that:
- provides a minimal managed API for StoreKit 2 purchase and restore flows;
- presents Apple’s offer-code redemption sheet on iOS 16+;
- exposes current entitlements, unfinished verified transactions, transaction ids, and signed JWS payloads;
- lets the consuming app finish a transaction explicitly after its own backend acknowledgement;
- exposes store-formatted subscription prices plus an optional annual-to-monthly equivalent formatted with StoreKit's native price style;
- redistributes the native wrapper `xcframework` inside the `.nupkg`;
- injects the wrapper into consuming apps through `buildTransitive` `NativeReference`.

## Repository layout

- `src/Kapusch.StoreKit2ApisForiOSComponents/` - NuGet project (managed API + buildTransitive)
- `src/Kapusch.StoreKit2ApisForiOSComponents/Native/iOS/` - Swift interop source and build scripts
- `samples/Kapusch.StoreKit2.iOS.Sample/` - source-mode iOS build sample
- `Docs/` - integration and source-mode notes

## Development and releases

`master` is the only long-lived branch. Make changes on short-lived feature branches and merge them
through pull requests after CI passes. Do not implement work directly on `release/*` branches.

- `vX.Y.Z-rc.N` and `vX.Y.Z` tags publish immutable packages to NuGet.org. Both tag forms must point
  to commits reachable from `master`.
- A manual publish with no version creates a unique preview on GitHub Packages.
- A manual version publish is allowed only when the workflow is dispatched from `master` and the
  version does not already exist on NuGet.org.

See [`Docs/Release.md`](Docs/Release.md) for versioning, historical-source, validation, and package
provenance rules.

## Build (local)

Prerequisites:
- macOS with Xcode 26.3 installed
- .NET SDK 10 (`global.json` pins the `10.0.202` feature band)

Build native wrapper:
- `bash src/Kapusch.StoreKit2ApisForiOSComponents/Native/iOS/build.sh`

Pack NuGet:
- `dotnet pack src/Kapusch.StoreKit2ApisForiOSComponents/Kapusch.StoreKit2ApisForiOSComponents.csproj -c Release -o artifacts/nuget`

Validate the package and sample:
- `python3 scripts/validate-nupkg.py artifacts/nuget/Kapusch.StoreKit2.iOS.0.1.0.nupkg`
- `dotnet build samples/Kapusch.StoreKit2.iOS.Sample/Kapusch.StoreKit2.iOS.Sample.csproj -c Release`

## License

MIT
