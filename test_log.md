# Test Log — Boutique Tailoring & Alteration Billing App

**Course:** DBTE7556 — Introduction to Python Programming  
**Student:** Mis-ab Muhammed Unais (PRN: `26030321018`)  
**Verified Files:** `tailoring_billing.py` (Phase 2 CLI) and `tailoring_billing_gradio.ipynb` (Phase 3 Gradio + `orders.json`)  

## 1. Automated Unit, Validation & Persistence Test Results (`tailoring_billing_gradio.ipynb`)

| ID | Test Case | Test Input | Expected Result | Actual Result | Status |
| --- | --- | --- | --- | --- | --- |
| TC-01 | Normal VIP (below AED 100 threshold) | `T-100`, `VIP`, `Sleeve alteration` `50` + `Button fix` `30` | Subtotal AED 80.00, Discount AED 0.00, VAT AED 4.00, Final Total AED 84.00 | Subtotal AED 80.00, Discount AED 0.00, VAT AED 4.00, Final Total AED 84.00 | **PASS** |
| TC-02 | Boundary VIP (exact AED 100 threshold) | `T-101`, `VIP`, `Sleeve alteration` `60` + `Hemming & press` `40` | 10% VIP discount applies: Subtotal AED 100.00, Discount AED 10.00, VAT AED 4.50, Final Total AED 94.50 | Subtotal AED 100.00, Discount AED 10.00, VAT AED 4.50, Final Total AED 94.50 | **PASS** |
| TC-03 | Standard customer at AED 100.00 (no discount) | `T-102`, `Standard`, `Suit tailoring` `100` | 0% discount (`TailoringOrder.discount()`): Discount AED 0.00, VAT AED 5.00, Final Total AED 105.00 | Subtotal AED 100.00, Discount AED 0.00, VAT AED 5.00, Final Total AED 105.00 | **PASS** |
| TC-04 | Invalid non-numeric price + recovery | `Sleeve alteration` `60`, then `Button fix` `ten`, then retry `10` | `ValueError`/`gr.Error`: `Enter a valid price greater than zero.`, cart stays at 1 item; retry adds `Button fix` at AED 10.00 | Caught `Enter a valid price greater than zero.`; cart preserved (1 item); retry succeeded: `Added 'Button fix' (AED 10.00).` (cart now 2 items) | **PASS** |
| TC-05 | Zero, negative, and non-finite prices | Prices: `-25`, `0`, `nan`, `inf`, `-inf` | All 5 rejected with `Enter a valid price greater than zero.` | All 5 raised `gr.Error`: `Enter a valid price greater than zero.` | **PASS** |
| TC-06 | Blank Order ID & blank Service Name | Order ID `"   "`; Service Name `"   "` with price `25` | `Enter the customer or order ID.` and `Enter the tailoring service name.` | Raised `Enter the customer or order ID.` and `Enter the tailoring service name.` | **PASS** |
| TC-07 | Missing active order & empty cart guards | `add_purchase` with `order=None`; `show_bill` on empty `T-104` | Reject both operations with clear `gr.Error` prompts | Raised `Start an order before adding an item.` and `Add at least one tailoring service before showing the bill.` | **PASS** |
| TC-08 | Load missing Order ID | `load_order("T-999")` | `gr.Error`: `No saved order found for ID 'T-999'.` | Raised `No saved order found for ID 'T-999'.` | **PASS** |
| TC-09 | JSON save & reload persistence | Save `T-101` (`AED 94.50`), reset `order = None`, `load_order("T-101")` | `orders.json` saves `T-101`; reload restores `VIP`, 2 cart rows, and receipt `AED 94.50` | `Order T-101 saved to orders.json.` -> `Loaded order T-101 from orders.json.`; type `VIP`, 2 rows, identical receipt (`AED 94.50`) | **PASS** |

## 2. Phase 2 CLI End-to-End Verification (`tailoring_billing.py`)

Executed `python tailoring_billing.py` with piped inputs covering `T-100` (VIP below threshold), `T-101` (VIP boundary AED 100.00 with invalid price `"ten"` rejected and retried as `40`), and `T-102` (Standard AED 100.00 with 0% discount):

```text
Customer / Order ID: Customer type (VIP/Standard) [VIP]: Service name or STOP: Price (AED): Added 'Sleeve alteration' at AED 50.00 (Items in order: 1).
Service name or STOP: Price (AED): Added 'Button fix' at AED 30.00 (Items in order: 2).
Service name or STOP: 
==================================================
### Boutique Tailoring & Alteration
**Order ID:** T-100  
**Customer Type:** VIP

| Service | Price (AED) |
| --- | ---: |
| Sleeve alteration | 50.00 |
| Button fix | 30.00 |

- **Valid service entries:** 2
- **Subtotal:** AED 80.00
- **Discount:** AED 0.00
- **VAT (5%):** AED 4.00
- **Final Total:** AED 84.00
==================================================
Start another order? yes/no: Customer / Order ID: Customer type (VIP/Standard) [VIP]: Service name or STOP: Price (AED): Added 'Sleeve alteration' at AED 60.00 (Items in order: 1).
Service name or STOP: Price (AED): Enter a valid price greater than zero.
Service name or STOP: Price (AED): Added 'Hemming & press' at AED 40.00 (Items in order: 2).
Service name or STOP: 
==================================================
### Boutique Tailoring & Alteration
**Order ID:** T-101  
**Customer Type:** VIP

| Service | Price (AED) |
| --- | ---: |
| Sleeve alteration | 60.00 |
| Hemming & press | 40.00 |

- **Valid service entries:** 2
- **Subtotal:** AED 100.00
- **Discount:** AED 10.00
- **VAT (5%):** AED 4.50
- **Final Total:** AED 94.50
==================================================
Start another order? yes/no: Customer / Order ID: Customer type (VIP/Standard) [VIP]: Service name or STOP: Price (AED): Added 'Suit tailoring' at AED 100.00 (Items in order: 1).
Service name or STOP: 
==================================================
### Boutique Tailoring & Alteration
**Order ID:** T-102  
**Customer Type:** Standard

| Service | Price (AED) |
| --- | ---: |
| Suit tailoring | 100.00 |

- **Valid service entries:** 1
- **Subtotal:** AED 100.00
- **Discount:** AED 0.00
- **VAT (5%):** AED 5.00
- **Final Total:** AED 105.00
==================================================
Start another order? yes/no:
```

**Summary:** 9/9 Gradio logic & persistence tests PASSED; Phase 2 CLI end-to-end piped run PASSED.
