// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0

// Command tubebe-verify checks an evidence proof bundle offline: canonicalisation, leaf, inclusion proof, checkpoint
// signature and COSE receipt against a file of trusted log keys, and the notaries' own receipts against their trust
// material, with no network access and no clock. It is the independent half of every proof: a reader never has to
// trust "verified: true" from the API.
//
//	tubebe-verify -bundle proof.cbor -keys log-keys.json [-rekor-key rekor.pub] [-tsa-ca tsa-chain.pem] [-witnesses policy.json] [-json]
//	tubebe-verify -link <Digital Link> -signing-keys signing-keys.json [-json]
//	tubebe-verify -version
//
// The bundle is CBOR or JSON (verify.Bundle, version 1 or 2); the keys file is a JSON array of OKP Ed25519 JWKs as
// Tubebe publishes them; -rekor-key is the Rekor log's public key (PEM, from Sigstore's TUF signing config) and
// -tsa-ca the PEM bundle the time-stamp authority's signer chains to. Without them a notary's receipt is not checked
// and the answer is capped at pending. -witnesses is the witness policy {"k": <n>, "witnesses": ["<C2SP verifier
// key>", ...]}: every cosignature on the checkpoint by a listed witness is verified (one that fails is
// proof_invalid), and fewer than k caps the answer at pending; without the file cosignatures are not checked. The
// answer is one of five states and the exit code says which:
//
//	0 confirmed      the proof chain verifies, a notary's own receipt for the checkpoint (a Rekor inclusion proof,
//	                 an RFC 3161 token) verified here against the trust material given, and the witness policy, when
//	                 given, is met
//	2 pending        the proof chain verifies; anchoring is submitted or reported by a provider, not verified here,
//	                 or the witness policy is not met
//	3 not_anchored   the proof chain verifies against the log's checkpoint; no anchor is recorded
//	4 proof_invalid  something does not verify (the detail names the step; a notary receipt or a witness cosignature
//	                 that fails is this)
//	5 unknown_key    the checkpoint or receipt is signed by a key outside the trusted set
//	1 usage or an unreadable file
//
// With -link it checks a brand's signed Digital Link instead (secure codes; package signedlink): the keys file is a
// brands' signing-key set as Tubebe gives it to authenticated partners once signed codes are switched on. Exit 0 valid, 4 invalid, 5 unknown_key, 6 unsigned, 1 usage or an unreadable
// file. An exact copy of a real pack still answers valid offline: the hidden secure code's reveal, online, is what
// tells a copy from the original.
package main

import (
	"crypto/sha256"
	"encoding/json"
	"flag"
	"fmt"
	"io"
	"os"
	"time"

	"developers.tubebe.africa/sdk/verify"
	"developers.tubebe.africa/sdk/verify/rekor"
	"developers.tubebe.africa/sdk/verify/signedlink"
	"developers.tubebe.africa/sdk/verify/tsa"
)

func main() { os.Exit(run(os.Args[1:], os.Stdout, os.Stderr)) }

var exitCodes = map[verify.State]int{verify.StateConfirmed: 0, verify.StatePending: 2, verify.StateNotAnchored: 3,
	verify.StateProofInvalid: 4, verify.StateUnknownKey: 5}

// tsaTrust adapts the TSA's offline verifier (which takes the checkpoint hash) to the bundle verifier (which gives
// the note).
type tsaTrust struct{ chain string }

func (t tsaTrust) VerifyAnchor(ev, checkpoint []byte) (string, time.Time, error) {
	return tsa.OfflineVerifier{CAChainPEM: t.chain}.Verify(ev, sha256.Sum256(checkpoint))
}

func run(args []string, stdout, stderr io.Writer) int {
	fs := flag.NewFlagSet("tubebe-verify", flag.ContinueOnError)
	fs.SetOutput(stderr)
	bundlePath := fs.String("bundle", "", "the proof bundle (CBOR or JSON)")
	keysPath := fs.String("keys", "", "the trusted log keys (a JSON array of Ed25519 JWKs)")
	rekorKey := fs.String("rekor-key", "", "the Rekor log's public key (PEM); without it a Rekor receipt is not checked")
	tsaCA := fs.String("tsa-ca", "", "the time-stamp authority's CA chain (PEM); without it an RFC 3161 token is not checked")
	witnessPath := fs.String("witnesses", "", `the witness policy {"k": n, "witnesses": [<verifier keys>]}; without it cosignatures are not checked`)
	asJSON := fs.Bool("json", false, "print the full result as JSON")
	showVersion := fs.Bool("version", false, "print the version and exit")
	link := fs.String("link", "", "a signed Digital Link to check instead of a bundle")
	signingKeys := fs.String("signing-keys", "", "the brands' signing-key set (a JSON file from Tubebe), with -link")
	if err := fs.Parse(args); err != nil {
		return 1
	}
	if *showVersion {
		fmt.Fprintln(stdout, "tubebe-verify", verify.Version)
		return 0
	}
	if *link != "" {
		if *bundlePath != "" || *signingKeys == "" {
			fmt.Fprintln(stderr, "usage: tubebe-verify -link <Digital Link> -signing-keys <file> [-json]")
			return 1
		}
		return runLink(*link, *signingKeys, *asJSON, stdout, stderr)
	}
	if *bundlePath == "" || *keysPath == "" {
		fmt.Fprintln(stderr, "usage: tubebe-verify -bundle <file> -keys <file> [-rekor-key <pem>] [-tsa-ca <pem>] [-witnesses <json>] [-json]")
		return 1
	}
	raw, err := os.ReadFile(*bundlePath)
	if err != nil {
		fmt.Fprintln(stderr, "bundle:", err)
		return 1
	}
	keyRaw, err := os.ReadFile(*keysPath)
	if err != nil {
		fmt.Fprintln(stderr, "keys:", err)
		return 1
	}
	keys, err := verify.ParseKeySet(keyRaw)
	if err != nil {
		fmt.Fprintln(stderr, err)
		return 1
	}
	trust := verify.ProviderTrust{}
	if *rekorKey != "" {
		pemText, err := os.ReadFile(*rekorKey)
		if err != nil {
			fmt.Fprintln(stderr, "rekor-key:", err)
			return 1
		}
		v, err := rekor.NewOfflineVerifier(string(pemText), keys)
		if err != nil {
			fmt.Fprintln(stderr, "rekor-key:", err)
			return 1
		}
		trust["rekor"] = v
	}
	if *tsaCA != "" {
		pemText, err := os.ReadFile(*tsaCA)
		if err != nil {
			fmt.Fprintln(stderr, "tsa-ca:", err)
			return 1
		}
		trust["tsa"] = tsaTrust{chain: string(pemText)}
	}
	var policy *verify.WitnessPolicy
	if *witnessPath != "" {
		spec, err := os.ReadFile(*witnessPath)
		if err != nil {
			fmt.Fprintln(stderr, "witnesses:", err)
			return 1
		}
		if policy, err = verify.ParseWitnessPolicy(spec); err != nil {
			fmt.Fprintln(stderr, "witnesses:", err)
			return 1
		}
	}
	bundle, err := verify.DecodeBundle(raw)
	if err != nil {
		fmt.Fprintln(stderr, err)
		return 1
	}
	result := verify.VerifyWithPolicy(bundle, keys, trust, policy)
	if *asJSON {
		enc := json.NewEncoder(stdout)
		enc.SetIndent("", "  ")
		_ = enc.Encode(result)
	} else {
		fmt.Fprintf(stdout, "%s\n", result.State)
		for _, c := range result.Checks {
			mark := "ok  "
			if !c.OK {
				mark = "FAIL"
			}
			fmt.Fprintf(stdout, "  %s %-16s %s\n", mark, c.Name, c.Detail)
		}
		if result.State != verify.StateProofInvalid && result.State != verify.StateUnknownKey {
			fmt.Fprintf(stdout, "  evidence %s, leaf %d of %d in %s, key %s\n", bundle.Envelope.EvidenceID, bundle.LeafIndex, result.TreeSize, result.Origin, result.KID)
			for _, c := range result.Cosignatures {
				fmt.Fprintf(stdout, "  cosigned by %s at %s\n", c.Witness, c.Time.UTC().Format(time.RFC3339))
			}
		}
	}
	return exitCodes[result.State]
}

var linkExitCodes = map[string]int{signedlink.StateValid: 0, signedlink.StateInvalid: 4, signedlink.StateUnknownKey: 5,
	signedlink.StateUnsigned: 6}

// runLink checks a signed Digital Link against the saved signing keys.
func runLink(link, keysPath string, asJSON bool, stdout, stderr io.Writer) int {
	raw, err := os.ReadFile(keysPath) // #nosec G304 -- the operator names the keys file on the command line, like every input here
	if err != nil {
		fmt.Fprintln(stderr, "signing-keys:", err)
		return 1
	}
	ks, err := signedlink.ParseKeySet(raw)
	if err != nil {
		fmt.Fprintln(stderr, err)
		return 1
	}
	r, err := signedlink.Verify(link, ks)
	if err != nil {
		fmt.Fprintln(stderr, "link:", err)
		return 1
	}
	if asJSON {
		b, _ := json.MarshalIndent(r, "", "  ")
		fmt.Fprintln(stdout, string(b))
	} else {
		line := r.State + "  GTIN " + r.Pack.GTIN + "  serial " + r.Pack.Serial
		if r.Detail != "" {
			line += "  (" + r.Detail + ")"
		}
		fmt.Fprintln(stdout, line)
	}
	return linkExitCodes[r.State]
}
