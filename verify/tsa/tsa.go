// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0

// Package tsa verifies, offline, an RFC 3161 time-stamp token that notarised a Tubebe evidence checkpoint: the
// message imprint is the checkpoint's SHA-256, the request's nonce is echoed, the CMS signature holds, and the signer
// chains to the given CA bundle with the time-stamping extended key usage. No network, no clock.
package tsa

import (
	"bytes"
	"crypto"
	"crypto/x509"
	"encoding/base64"
	"encoding/json"
	"encoding/pem"
	"errors"
	"fmt"
	"math/big"
	"strings"
	"time"

	"github.com/digitorus/pkcs7"
	"github.com/digitorus/timestamp"
)

// Evidence is the provider's JSON kept in Submission.Response and Proof.Evidence: everything an offline verifier
// needs besides the CA chain and the checkpoint hash.
type Evidence struct {
	Token   string `json:"token"`           // DER TimeStampToken, base64 (std)
	Nonce   string `json:"nonce,omitempty"` // the request's nonce, big-endian bytes, base64 (std)
	URL     string `json:"url"`             // the TSA that answered
	GenTime string `json:"gen_time"`        // RFC 3339, UTC
	Serial  string `json:"serial"`          // decimal
}

// ErrMalformedEvidence: the evidence bytes are not the provider's JSON at all. Every other verification failure is a
// verdict about the token, reported as such.
var ErrMalformedEvidence = errors.New("tsa: evidence is not the provider's JSON")

// Verification is what a verified token says: when it was issued, by whom, under which serial.
type Verification struct {
	GenTime  time.Time
	Serial   string
	SignerCN string
	Detail   string
}

// VerifyToken verifies the provider's evidence JSON offline against a CA chain in PEM: the message imprint is the
// SHA-256 checkpoint hash, the nonce (when the evidence carries one) is echoed, the CMS signature holds, and the
// signer chains to the bundle with the TimeStamping extended key usage. A failure is err != nil; ErrMalformedEvidence
// is the one failure that is about the bytes rather than the token. tubebe-verify and the
// Tubebe server call this.
func VerifyToken(evidenceJSON []byte, checkpointHash [32]byte, caChainPEM string) (Verification, error) {
	return verifyToken(evidenceJSON, checkpointHash, caChainPEM)
}

// OfflineVerifier is VerifyToken with the chain fixed, for the bundle verifier's check list.
type OfflineVerifier struct{ CAChainPEM string }

// Verify answers the token's detail and genTime, or err != nil when it does not verify.
func (o OfflineVerifier) Verify(evidence []byte, checkpointHash [32]byte) (detail string, at time.Time, err error) {
	v, err := verifyToken(evidence, checkpointHash, o.CAChainPEM)
	if err != nil {
		return "", time.Time{}, err
	}
	return v.Detail, v.GenTime, nil
}

func verifyToken(evidenceJSON []byte, checkpointHash [32]byte, caChainPEM string) (Verification, error) {
	var ev Evidence
	if err := json.Unmarshal(evidenceJSON, &ev); err != nil {
		return Verification{}, fmt.Errorf("%w: %v", ErrMalformedEvidence, err)
	}
	tokenDER, err := base64.StdEncoding.DecodeString(ev.Token)
	if err != nil || len(tokenDER) == 0 {
		return Verification{}, errors.New("evidence token is not base64 DER")
	}
	// Parse checks the CMS signature with the embedded signer certificate (pkcs7.Verify with no trust store): a
	// token whose signature does not hold never gets past here.
	ts, err := timestamp.Parse(tokenDER)
	if err != nil {
		return Verification{}, fmt.Errorf("token does not parse: %v", err)
	}
	if ts.HashAlgorithm != crypto.SHA256 {
		return Verification{}, fmt.Errorf("token imprint uses %v, not SHA-256", ts.HashAlgorithm)
	}
	if !bytes.Equal(ts.HashedMessage, checkpointHash[:]) {
		return Verification{}, errors.New("token imprint is not this checkpoint's hash")
	}
	if ev.Nonce != "" {
		want, err := base64.StdEncoding.DecodeString(ev.Nonce)
		if err != nil {
			return Verification{}, errors.New("evidence nonce is not base64")
		}
		if ts.Nonce == nil || !bytes.Equal(ts.Nonce.Bytes(), new(big.Int).SetBytes(want).Bytes()) {
			return Verification{}, errors.New("token nonce differs from the request's")
		}
	}
	if len(ts.Certificates) == 0 {
		return Verification{}, errors.New("token carries no certificate")
	}
	// The signer is the certificate the SignerInfo names by issuer and serial; the token may carry others (its chain).
	p7, err := pkcs7.Parse(tokenDER)
	if err != nil {
		return Verification{}, fmt.Errorf("token CMS does not parse: %v", err)
	}
	signer := p7.GetOnlySigner()
	if signer == nil {
		return Verification{}, errors.New("token has no single signer certificate")
	}
	if strings.TrimSpace(caChainPEM) == "" {
		return Verification{}, errors.New("no CA chain to verify the signer against")
	}
	roots, intermediates, err := ParseChain(caChainPEM)
	if err != nil {
		return Verification{}, fmt.Errorf("CA chain: %v", err)
	}
	for _, c := range ts.Certificates {
		intermediates.AddCert(c)
	}
	// Verification is as at genTime (RFC 3161 section 4: the token stays verifiable while the chain was valid when
	// it was issued), so an expired TSA certificate still verifies an old token, and a token dated after the
	// certificate's end does not. Revocation is out of scope here: the chain bundle is the operator's trust decision.
	if _, err := signer.Verify(x509.VerifyOptions{Roots: roots, Intermediates: intermediates,
		KeyUsages: []x509.ExtKeyUsage{x509.ExtKeyUsageTimeStamping}, CurrentTime: ts.Time}); err != nil {
		return Verification{}, fmt.Errorf("signer does not chain to the CA bundle at genTime: %v", err)
	}
	gen := ts.Time.UTC()
	serial := "0"
	if ts.SerialNumber != nil {
		serial = ts.SerialNumber.String()
	}
	cn := signer.Subject.CommonName
	return Verification{GenTime: gen, Serial: serial, SignerCN: cn,
		Detail: fmt.Sprintf("RFC 3161 token by %s at %s, serial %s", cn, gen.Format(time.RFC3339), serial)}, nil
}

// parseChain splits a PEM bundle into roots (self-signed) and intermediates (the rest). Every block must be a
// certificate: a stray key or a typo in the bundle is a configuration error, not something to skip.
func ParseChain(pemText string) (roots, intermediates *x509.CertPool, err error) {
	roots, intermediates = x509.NewCertPool(), x509.NewCertPool()
	rest := []byte(pemText)
	n := 0
	for {
		var block *pem.Block
		block, rest = pem.Decode(rest)
		if block == nil {
			break
		}
		if block.Type != "CERTIFICATE" {
			return nil, nil, fmt.Errorf("PEM block %d is %q, not a certificate", n+1, block.Type)
		}
		cert, err := x509.ParseCertificate(block.Bytes)
		if err != nil {
			return nil, nil, fmt.Errorf("certificate %d: %w", n+1, err)
		}
		n++
		if bytes.Equal(cert.RawIssuer, cert.RawSubject) {
			roots.AddCert(cert)
		} else {
			intermediates.AddCert(cert)
		}
	}
	if n == 0 {
		return nil, nil, errors.New("no certificate in the PEM bundle")
	}
	return roots, intermediates, nil
}
