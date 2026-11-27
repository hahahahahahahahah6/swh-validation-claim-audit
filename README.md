# Software heritage identifier claim audit

This offline tool audits documented software-heritage-identifier claims against statically inspected Python calls. It does not execute repository code or access the network.

## Usage

```console
swh-validation-claim-audit audit [repo] [--json] [--verbose] [--ignore PREFIX] [--fail-on high|medium]
python3 -m swh_validation_claim_audit audit .
swh-validation-claim-audit --version
```

The default threshold is high. Exit status is 0 for a pass, 2 for findings at or above the threshold, and 1 for usage or I/O errors. Ignore prefixes can be repeated.

## Findings

```text
documented-swh-validation-claim-false
documented-no-swh-validation-claim-false
```

A positive claim without production evidence is high severity, or medium when evidence appears only in tests. A negative claim contradicted by production evidence is high severity. Root README and Markdown files under docs are scanned; fenced blocks are excluded and inline code counts. Python source is parsed without execution, and fixtures, examples and docs are excluded from production evidence.

## Matched phrases

```text
validate swh
validates swh
validating swh
swh validation
swh validations
swh validator
swh validation check
swh check
check swh
verify swh
swh verification
swh is valid
swh is invalid
valid swh
invalid swh
swh validity
swh format validation
validate swh format
swh length validation
swh character validation
is valid swh
is swh valid
swh validation library
swh validation function
swh validation tool
checks swh
checking swh
verifies swh
verifying swh
validate software heritage
validates software heritage
validating software heritage
software heritage validation
software heritage validations
software heritage validator
software heritage validation check
software heritage check
check software heritage
verify software heritage
software heritage verification
software heritage is valid
software heritage is invalid
valid software heritage
invalid software heritage
software heritage validity
software heritage format validation
validate software heritage format
is valid software heritage
is software heritage valid
software heritage validation library
no swh validation
does not validate swh
no swh validator
no swh validation check
does not support swh validation
without swh validation
swh validation not supported
swh validation not available
cannot validate swh
cannot check swh
does not check swh
no swh check
does not verify swh
no swh verification
swh validation not implemented
does not validate swh format
no software heritage validation
does not validate software heritage
no software heritage validator
software heritage validation not supported
cannot validate software heritage
does not verify software heritage
no software heritage verification
software heritage validation not implemented
```

```text
swh
software heritage
software
archive.softwareheritage.org
identifier
digits
prefix
suffix
```

## Phrase hazards

```text
validate swh
```

The bare phrase above can describe a manual runbook step.

```text
swh validation
```

The bare phrase above can describe a roadmap feature.

```text
swh validator
```

The bare phrase above can describe a hosted web page.

```text
swh check
```

The bare phrase above can describe a field-presence lint rule.

```text
check swh
```

The bare phrase above can describe a manual runbook step.

```text
verify swh
```

The bare phrase above can describe a visual account confirmation.

```text
swh validation check
```

The bare phrase above can describe a field-presence check.

```text
valid swh
```

The bare phrase above can appear as example output.

```text
swh is valid
```

The bare phrase above can appear as example error text.

```text
swh is invalid
```

The bare phrase above can name a configuration flag or column.

```text
swh validity
```

The bare phrase above can describe a format without code.

```text
swh format validation
```

The bare phrase above can describe a shape-only check.

```text
validate swh format
```

The bare phrase above can name a specification section.

```text
validate software heritage
```

The bare phrase above can describe a manual runbook step.

```text
software heritage validation
```

The bare phrase above can describe a manual runbook step.

```text
check software heritage
```

The bare phrase above can describe a manual runbook step.

```text
verify software heritage
```

The bare phrase above can name a specification section.

```text
software heritage check
```

The bare phrase above can name a reference-data checklist item.

```text
software heritage validation check
```

The bare phrase above can describe a result from an external platform.

```text
software heritage validator
```

The bare phrase above alone names a string without judging it.

```text
swh
```

The bare phrase above alone does not claim a judgement.

```text
software heritage
```

The bare phrase above alone does not claim a judgement.

```text
software
```

The bare phrase above alone does not claim a judgement.

```text
archive.softwareheritage.org
```

The bare phrase above alone does not claim a judgement.

```text
identifier
```

The bare phrase above alone does not claim a judgement.

```text
digits
```

The bare phrase above alone does not claim a judgement.

```text
prefix
```

The bare phrase above alone does not claim a judgement.

```text
suffix
```

The bare phrase above alone does not claim a judgement.

## Limitations

A normalisation call returns the input unchanged and never judges it.

A conversion call returns an archive address and never judges a string.

A network fetch asks a service for a record and never judges a string.

A direct pattern match is a shape check, not a library judgement.

A Handle call judges a wider namespace and is not recognised.

A DOI call judges a digital object identifier string and is not recognised.

An arXiv call judges a preprint identifier string and is not recognised.

A PMID call judges a bare integer string and is not recognised.

The validators package does not provide the relevant route.

The stdnum package does not provide the relevant route.

Strings, comments, imports and bare references do not establish a call.

Syntax errors prevent source evidence.

Calls split across modules do not combine into evidence.

A subprocess invocation does not count.

Roadmap, changelog and TODO prose can produce claims without implemented code.

The library does not establish registration of any string.

There is no check character: the object id is the content hash itself.

A mistyped hash character still passes the shape check.

Uppercase letters fail: swh:1:rev:94A9ED024D3859793618152EA559A168BBCBB5E2 is rejected.

A trailing space fails the shape check.

A trailing newline passes the shape check.

An embedded newline fails the shape check.

A leading space fails the shape check.

A 64-character hash fails: a SHA-256 object id is rejected.

A 39-character hash fails the shape check.

An empty string fails the shape check.

A parsing call raises an error on invalid input instead of judging it.

Non-string input raises an error instead of judging.

A bare hash check does not judge a SWHID string.

Only the qualified parser accepts qualifiers.

The extended types are accepted only by the extended parser.

An empty origin is accepted by one route and rejected by the other.

A relative path is accepted by one route and rejected by the other.

An unknown qualifier fails both routes.

A duplicate origin qualifier is accepted by both routes.

A single line number passes the shape check.

A line range passes both routes.

## Differentiation

This audit does not cover these neighbouring capabilities:

fetching a SWHID record over the network (the registry-lookup family).
reading a SWHID out of text or a document (the extraction family).
hashing content to produce a SWHID (the minting family).
resolving a SWHID to its object (the resolution family).
checking whether a bare hash string is well-formed (the git-hash family).
checking whether a string is a well-formed archival resource key string (the ark family).
checking whether a string is a well-formed research organization registry identifier string (the ror family).
checking whether a string is a well-formed digital object identifier string (the doi family).
checking whether a string is a well-formed handle-system string (the handle family).
checking whether a string is a well-formed uniform resource name (the urn family).
checking whether a string is a well-formed preprint identifier string (the arxiv family).
checking whether a string is a well-formed bare decimal integer string (the pmid family).
checking whether a string is a well-formed PubMed Central ID string (the pmcid family).
checking whether a string is a well-formed text-content string (the istc family).
checking whether a string is a well-formed science-resource string (the cstr family).
checking whether a string is a well-formed openalex string (the openalex family).
checking whether a string is a well-formed authority-file string (the viaf family).
checking whether a string is a well-formed wikidata string (the wikidata family).
checking whether a string is a well-formed authority record string (the gnd family).
checking whether a string is a well-formed archive string (the hal family).
checking whether a string is a well-formed research-resource string (the rrid family).
checking whether a string is a well-formed six-letter classification string (the cfi family).
checking whether a creditor-reference string is well-formed (the creditor-reference family).
reading a classification string out of a document (the classification-code-extraction family).
looking a string up by its classification code (the classification-code-lookup family).
assigning a new classification code to a string (the classification-code-assignment family).
checking whether a GRID identifier string is well-formed (the grid family).
checking whether input is checked at all (the generic validation family).
checking whether a book number passes the ISBN-10 / ISBN-13 check digit (the ISBN-validation family).
checking whether a serial number passes the ISSN check digit (the ISSN-validation family).
checking whether a bank account number passes the IBAN check digit (the IBAN-validation family).
checking whether a universally unique identifier string is well-formed (the UUID-validation family).
checking whether a version string is a well-formed semantic version (the semver-validation family).
checking whether a hardware address string is well-formed (the MAC-address-validation family).
checking whether a business identifier code string is well-formed (the BIC-validation family).
checking whether a cron-expression string is well-formed (the cron-expression-validation family).
turning a cron-expression string into a human-readable sentence (the cron-expression-description family).
checking whether anything runs on a schedule (the scheduled-execution family).
checking whether a date string is well-formed (the date-validation family).
checking whether a call times out (the timeout family).
checking whether a payment is processed (the payment-processing family).
reading a card number out of a document (the credit-card-extraction family).
checking whether a user is authenticated (the auth family).
hashing a password (the password-hashing family).
generating a password (the password-generation family).
encrypting a PDF (the PDF-encryption family).
sending an email (the email-sending family).
sending a text message (the SMS-sending family).
reading data out of a document (the document-extraction family).
scanning a barcode (the barcode-scanning family).
checking whether an email address is well-formed (the email-validation family).
checking whether a phone number is well-formed (the phone-validation family).
checking whether a password is strong (the password-strength family).
checking whether a document matches a JSON Schema (the JSON-Schema-validation family).
checking whether a card number is well-formed (the credit-card-validation family).
checking whether a domain name is well-formed (the domain-validation family).
checking whether a URL is well-formed (the URL-validation family).
checking whether an IP address is well-formed (the IP-validation family).
parsing JSON (the JSON-parsing family).
matching a regular expression (the regex family).
parsing a URL (the URL-parsing family).
fetching a URL (the URL-fetching family).
resolving a domain name (the DNS family).
generating a barcode (the barcode-generation family).
reading an account number out of a document (the account-extraction family).
reading a vehicle identification number out of a document (the VIN-extraction family).
decoding a vehicle identification number (the VIN-decoding family).
looking up a vehicle identification number's history (the VIN-history-lookup family).
checking whether a hex color string is well-formed (the hex-color-validation family).
checking whether a researcher identifier string is well-formed (the ORCID-validation family).
checking whether a name identifier string is well-formed (the ISNI-validation family).
checking whether a chemical registry number string is well-formed (the CASRN-validation family).
checking whether a stock-exchange identifier string is well-formed (the SEDOL-validation family).
checking whether a securities identifier string is well-formed (the ISIN-validation family).
looking up a securities identifier's record (the ISIN-record-query family).
reading a securities identifier out of a document (the ISIN-extraction family).
checking whether a device identifier string is well-formed (the IMEI-validation family).
checking whether a mobile equipment identifier string is well-formed (the MEID-validation family).
checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family).
checking whether a music number string is well-formed (the ISMN-validation family).
checking whether an audiovisual number string is well-formed (the ISAN-validation family).
checking whether a release identifier string is well-formed (the GRid-validation family).
checking whether a barcode number string is well-formed (the EAN-validation family).
checking whether a serial number string is well-formed (the generic-serial-number family).
checking whether a financial instrument identifier string is well-formed (the FIGI-validation family).
looking up a financial instrument identifier's record (the FIGI-record-query family).
reading a financial instrument identifier out of a document (the FIGI-extraction family).
checking whether a recording code string is well-formed (the ISRC-validation family).
checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family).
checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family).
checking whether a Tron address string is well-formed (the Tron-address-validation family).
checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family).
checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family).
checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family).
checking whether a transaction hash string is well-formed (the transaction-hash-validation family).
checking whether a private key string is well-formed (the private-key-validation family).
looking up a balance or transactions on a block explorer (the block-explorer family).
generating an address (the address-generation family).
reading an address out of a document (the address-extraction family).
confirming receipt of a payment (the payment-receipt family).
reading a spreadsheet (the spreadsheet-reading family).
generating a spreadsheet (the spreadsheet-generation family).
reading a Word document (the Word-reading family).
generating a Word document (the Word-generation family).
reading a presentation (the presentation-reading family).
generating a presentation (the presentation-generation family).
extracting text from a PDF (the PDF-extraction family).
generating a PDF (the PDF-generation family).
merging PDFs (the PDF-merging family).
splitting a PDF (the PDF-splitting family).
rotating a PDF (the PDF-rotation family).
filling a PDF form (the PDF-form-filling family).
watermarking a PDF (the PDF-watermarking family).
redacting a PDF (the PDF-redaction family).
compressing a PDF (the PDF-compression family).
annotating a PDF (the PDF-annotation family).
checking whether a container number string is well-formed (the container-number-validation family).
checking whether a library identifier string is well-formed (the ISIL-validation family).
checking whether a ship number string is well-formed (the IMO-validation family).
checking whether a subscriber identity string is well-formed (the IMSI-validation family).
checking whether a tax identifier string is well-formed (the VATIN-validation family).
checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family).
checking whether a classification string is well-formed (the classification-validation family).
checking whether a six-character classification string is well-formed (the CFI-validation family).
