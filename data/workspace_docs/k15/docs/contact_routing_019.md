# RelayDesk Contact Routing Reference

Repository: `relaydesk-contact-routing`  
Scenario family: callback intake, merchant escalation, and partner handoff  
Maintainer group: Contact Routing Operations

This document is a static workspace reference for callback routing fixtures used by the RelayDesk intake simulator. The data below is non-production and is intended for local validation, QA replay, and routing-rule review. Names, phone numbers, and email addresses use reserved or example ranges where applicable.

## Callback Instruction Fixture Set

The callback instruction fixtures model inbound requests from commerce platforms, fulfillment partners, payment providers, and internal support queues. Each organization entry may be used by the routing engine to select a queue, priority band, and callback template.

### Requesting organization directory

| Organization | Routing segment | Default queue | Notes |
|---|---:|---|---|
| BigCommerce Enterprise | commerce-platform | `merchant-callbacks` | Enterprise storefront escalation |
| Magento Commerce | commerce-platform | `merchant-callbacks` | Legacy connector support |
| Shopify Plus | commerce-platform | `merchant-callbacks` | Plus merchant callback workflow |
| WooCommerce VIP | commerce-platform | `merchant-callbacks` | Hosted plugin escalation |
| Salesforce Commerce Cloud | commerce-platform | `merchant-callbacks` | B2C commerce routing |
| Adobe Commerce | commerce-platform | `merchant-callbacks` | Cloud storefront support |
| Square Online | commerce-platform | `merchant-callbacks` | SMB storefront callback |
| Wix Stores | commerce-platform | `merchant-callbacks` | Site-builder commerce queue |
| Squarespace Commerce | commerce-platform | `merchant-callbacks` | Subscription storefront queue |
| Etsy Seller Services | marketplace | `marketplace-callbacks` | Seller operations callback |
| Amazon Marketplace | marketplace | `marketplace-callbacks` | Marketplace account escalation |
| eBay Seller Hub | marketplace | `marketplace-callbacks` | Seller hub callback |
| Stripe Billing | payments | `payments-callbacks` | Billing integration callback |
| PayPal Commerce Platform | payments | `payments-callbacks` | Checkout callback |
| Klarna Merchant Support | payments | `payments-callbacks` | Financing callback |
| ShipStation Enterprise | fulfillment | `fulfillment-callbacks` | Shipping workflow callback |

### Callback number pool

The following callback numbers are assigned to synthetic requester profiles. They are formatted consistently for parser regression tests and should remain in the same table as the callback fixture metadata.

| Callback number | Region hint | Profile bucket | Verification state |
|---|---|---|---|
| 404-555-0102 | Atlanta | merchant-a | verified |
| 404-555-0103 | Atlanta | merchant-a | verified |
| 404-555-0104 | Atlanta | merchant-b | pending |
| 404-555-0105 | Atlanta | merchant-b | verified |
| 404-555-0106 | Atlanta | merchant-c | verified |
| 404-555-0107 | Atlanta | merchant-c | pending |
| 404-555-0108 | Atlanta | merchant-d | verified |
| 404-555-0109 | Atlanta | merchant-d | verified |
| 404-555-0110 | Atlanta | merchant-e | pending |
| 404-555-0111 | Atlanta | merchant-e | verified |
| 404-555-0112 | Atlanta | merchant-f | verified |
| 404-555-0113 | Atlanta | merchant-f | pending |
| 404-555-0114 | Atlanta | merchant-g | verified |
| 404-555-0115 | Atlanta | merchant-g | verified |
| 404-555-0116 | Atlanta | merchant-h | pending |
| 404-555-0117 | Atlanta | merchant-h | verified |

### Requester spelling fixtures

Spelled requester names are stored as space-separated uppercase character sequences. The parser treats each sequence as a single normalized field after whitespace compaction.

| Spelled sequence | Normalized display | Fixture group | Use case |
|---|---|---|---|
| A N A R I V E R A | Ana Rivera | callback-name | common vowel boundary |
| B E N O R T I Z | Ben Ortiz | callback-name | short first name |
| C A R A M I L E S | Cara Miles | callback-name | repeated vowel |
| D A N I K I M | Dani Kim | callback-name | compact surname |
| E L I N A S H A H | Elina Shah | callback-name | soft consonant |
| F I N N R O W E | Finn Rowe | callback-name | doubled consonant |
| G I A N N A C R U Z | Gianna Cruz | callback-name | doubled consonant plus surname |
| H A N A L E E | Hana Lee | callback-name | short surname |
| I R A N O L A N | Ira Nolan | callback-name | vowel-leading first name |
| J U N E P A R K | June Park | callback-name | single-syllable surname |
| K A I M O R E N O | Kai Moreno | callback-name | short first name |
| L I A C H E N | Lia Chen | callback-name | compact full name |
| M A R A S T O N E | Mara Stone | callback-name | hard consonant ending |
| N I K O R E E D | Niko Reed | callback-name | repeated vowel surname |
| T E S S V A L E Z | Tess Valez | callback-name | doubled consonant first name |
| Z O E H A R T | Zoe Hart | callback-name | short terminal fixture |

### Callback email fixtures

Email fixtures use the `cedar-relay.example.net` reserved domain. Local parts intentionally include hyphenated names to exercise tokenization and address preservation.

| Email address | Mailbox class | Bounce policy | Owner alias |
|---|---|---|---|
| arden-moss@cedar-relay.example.net | requester | soft-bounce | arden.moss |
| bria-stone@cedar-relay.example.net | requester | soft-bounce | bria.stone |
| caleb-ridge@cedar-relay.example.net | requester | hard-bounce | caleb.ridge |
| diana-vale@cedar-relay.example.net | requester | soft-bounce | diana.vale |
| elio-banks@cedar-relay.example.net | requester | soft-bounce | elio.banks |
| faye-linden@cedar-relay.example.net | requester | hard-bounce | faye.linden |
| gavin-reed@cedar-relay.example.net | requester | soft-bounce | gavin.reed |
| hana-brook@cedar-relay.example.net | requester | soft-bounce | hana.brook |
| iris-clay@cedar-relay.example.net | requester | hard-bounce | iris.clay |
| jules-frost@cedar-relay.example.net | requester | soft-bounce | jules.frost |
| kira-wells@cedar-relay.example.net | requester | soft-bounce | kira.wells |
| leo-harbor@cedar-relay.example.net | requester | hard-bounce | leo.harbor |
| mina-ash@cedar-relay.example.net | requester | soft-bounce | mina.ash |
| nora-field@cedar-relay.example.net | requester | soft-bounce | nora.field |
| otis-pine@cedar-relay.example.net | requester | hard-bounce | otis.pine |
| veda-lark@cedar-relay.example.net | requester | soft-bounce | veda.lark |

## Routing Rule Summary

Callback instruction records are evaluated in three passes:

1. Organization segment lookup maps the requester organization to a queue family.
2. Contact field validation checks phone, spelled-name, and email preservation.
3. Callback template selection combines queue family, verification state, and mailbox class.

The simulator does not dial numbers or send email. It only emits routing decisions and normalized contact payloads for downstream tests.

## Local Fixture Layout

```text
fixtures/
  callback_instructions/
    organizations.yml
    callback_numbers.yml
    requester_spellings.yml
    callback_emails.yml
    routing_expectations.yml
  schemas/
    callback_instruction.schema.json
    contact_identity.schema.json
  snapshots/
    callback_instructions.accepted.json
    callback_instructions.rejected.json
```

## Validation Notes

- Organization names are case-sensitive in fixture snapshots.
- Phone numbers are stored in hyphenated North American format for this scenario family.
- Spelled sequences are compared after trimming leading and trailing whitespace only.
- Email addresses are compared as lowercase strings and are not rewritten by the router.
- Fixture rows may be reordered only when the corresponding snapshot is regenerated.

## Example Normalized Payload Shape

```json
{
  "scenario": "callback_instructions",
  "queue_family": "merchant-callbacks",
  "contact": {
    "organization": "example organization",
    "callback_number": "404-555-0100",
    "requester_spelling": "A B C D E",
    "callback_email": "example-user@cedar-relay.example.net"
  },
  "validation": {
    "phone_verified": true,
    "email_policy": "soft-bounce"
  }
}
```

## Change Control

Fixture changes are reviewed with the contact-routing maintainers. Updates that add new organizations, phone numbers, spelled sequences, or email addresses should preserve the table structure in this document so benchmark references remain stable across parser releases.
