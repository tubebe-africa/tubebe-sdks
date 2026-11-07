# contract/

- `openapi.yaml`: the public Tubebe API contract (OpenAPI 3.1) that both SDKs are generated from, exactly as
  published at [developers.tubebe.africa/openapi.yaml](https://developers.tubebe.africa/openapi.yaml). It is here so
  that the SDKs can be checked and tested against it. Its own terms are stated in its `info.license`: use of the
  Tubebe API is governed by the terms of your API access. The Apache License 2.0 of this repository covers the SDK
  client code; it is not a licence to the Tubebe API or service.
- `webhook-vectors.json`: webhook signature test vectors made by the API's own signer, with fake secrets only.
- `requests.json`: the requests the contract tests send, built from the contract's examples (synthetic data).
