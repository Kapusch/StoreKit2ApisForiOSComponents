# Sample

`Kapusch.StoreKit2.iOS.Sample` is a minimal iOS app that references the package project in source
mode. It intentionally does not perform a purchase; its purpose is to prove that the managed API,
native wrapper reference, and iOS application link together.

Build the native wrapper first, then build the sample:

```bash
bash src/Kapusch.StoreKit2ApisForiOSComponents/Native/iOS/build.sh
dotnet build samples/Kapusch.StoreKit2.iOS.Sample/Kapusch.StoreKit2.iOS.Sample.csproj -c Release
```
