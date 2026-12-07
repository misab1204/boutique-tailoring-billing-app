# Boutique Tailoring & Alteration Billing App

**Course:** Introduction to Python Programming (`DBTE7556`)  
**Institution:** Symbiosis International University Dubai — BCA (Year 1), Fall 2026 (AY 2026–27)  
**Instructor:** Dr. C. Komathi Jeyakaran  
**Assessment:** CA4 — Python Application Project & Viva Voce (20 Marks)  
**Student:** Mis-ab Muhammed Unais (`PRN: 26030321018`) — Individual Project  

---

## Overview

The **Boutique Tailoring & Alteration Billing App** helps a boutique counter associate open customer tailoring orders, record alteration or custom-stitching services with prices in AED, calculate totals with a **10% VIP discount** (when subtotal >= AED 100.00) and **5% VAT**, display an itemised Markdown receipt, and persist confirmed orders to `orders.json` so they can be reloaded by Order ID after restarting the application.

## Key Features

- **Customer Type Support (`VIP` & `Standard`)**: Uses OOP inheritance — `TailoringOrder` (0% default discount for Standard orders) and `VIPTailoringOrder` (overrides `discount()` to apply 10% off at AED 100.00+).
- **Strict Input Validation & State Preservation**: `validate_price()` uses `try / except ValueError` and rejects non-numeric, zero, negative, `NaN`, and `inf` prices. In Gradio, validation errors raise `gr.Error` without losing existing cart items in `gr.State`.
- **Interactive Gradio 6 UI**: Two-column `gr.Blocks` layout with `gr.themes.Soft(primary_hue="teal", neutral_hue="slate")`, read-only Cart `gr.Dataframe`, live Status `gr.Textbox`, and Markdown receipt `gr.Markdown`.
- **JSON Persistence (`orders.json`)**: `read_saved_orders()` and `write_saved_orders()` save and reload orders by Order ID using only Python's built-in `json` module (`try / except (FileNotFoundError, json.JSONDecodeError)` — no `os` import required).

## Summary of Changes from the Phase 1 Plan

1. **Added `Customer type` Radio (`VIP` / `Standard`)**: Phase 1 originally planned 3 textboxes and always created `VIPTailoringOrder`. Adding `gr.Radio(["VIP", "Standard"], value="VIP")` (and a matching CLI prompt) makes both `TailoringOrder` and `VIPTailoringOrder` actively usable, and `load_order()` restores the saved customer type back to the radio button.
2. **Removed `os` Dependency for JSON Storage**: `read_saved_orders()` handles missing or corrupt files using `try / except (FileNotFoundError, json.JSONDecodeError): return {}` instead of `os.path.exists()`.
3. **Helper Decomposition & Course-Style Simplification**: Extracted `read_saved_orders()`, `write_saved_orders()`, and `build_cart_rows()` (plain `for` loop), aligned with the Week 10 OOP & Gradio lab structure.
4. **Gradio Error Popups & Sequential Queue**: Validation raises `gr.Error(...)` and all button `.click()` events use `concurrency_id="order"`.

---

## Repository Contents

| File | Phase | Description |
| --- | --- | --- |
| `Boutique_Tailoring_Requirements_Sheet.docx` | Phase 1 | Full problem statement, feature plan, wireframe, and flowchart |
| `BoutiqueTailoringRequirementsSheetConcisev.pdf` | Phase 1 | Concise 2-page requirements sheet PDF |
| `tailoring_billing.py` | Phase 2 | Runnable Python OOP CLI billing application |
| `tailoring_billing_gradio.ipynb` | Phase 3 | Complete Gradio 6 + JSON persistence Jupyter/Colab notebook |
| `orders.json` | Phase 3 | Sample persisted order record (`T-101`, VIP, Final Total AED 94.50) |
| `requirements.txt` | Phase 3–4 | Required Python package (`gradio>=6,<7`) |
| `Boutique_Tailoring_Final_Report.docx` / `.pdf` | Phase 4 | Final CA4 report (Sections 1–5 + Appendix) |
| `test_log.md` | Phase 4 | Automated unit, validation, persistence, and CLI test evidence |
| `progress_record.md` / `progress.json` | Phase 4 | Phase-by-phase progress review record |

---

## Required Packages

- **Python 3.10+** (tested on Python 3.11)
- **Gradio 6** (`gradio>=6,<7`) — see `requirements.txt`
- Standard library only for core logic & persistence (`json`)

Install dependencies locally:

```bash
pip install -r requirements.txt
```

---

## How to Launch the Application

### Option A: Google Colab / Jupyter Notebook (Recommended)
1. Upload or open `tailoring_billing_gradio.ipynb` (and optionally `orders.json` in the same working directory).
2. Run Cell 1 (`%pip install "gradio>=6,<7"`) once.
3. Run all remaining cells from top to bottom.
4. Open the local or Gradio preview URL shown below the final `demo.launch(...)` cell.

### Option B: Phase 2 Command-Line Version (Local Python)
```bash
python tailoring_billing.py
```

---

## How to Save, Restart, and Open a Saved Record

1. **Create and Save an Order (`T-101`):**
   - Enter `T-101` in **Customer / Order ID** and keep **VIP** selected, then click **Start order**.
   - Add `Sleeve alteration` at `60` and `Hemming & press` at `40` using **Add item**.
   - Click **Show bill** to view the receipt (**Subtotal AED 100.00**, **Discount AED 10.00**, **VAT AED 4.50**, **Final Total AED 94.50**).
   - Click **Save order** — status confirms `Order T-101 saved to orders.json.`.
2. **Restart and Reopen the Saved Record:**
   - Restart the notebook kernel / Gradio app so the in-memory `gr.State` is empty.
   - Type `T-101` in **Customer / Order ID** and click **Load order**.
   - The app reads `orders.json`, restores **VIP** on the Customer type radio, reloads both services into the **Cart**, and displays the exact **AED 94.50** receipt.

---

## Test Summary

All **9 automated Gradio logic/persistence tests** and the **Phase 2 CLI end-to-end piped verification** passed. See [`test_log.md`](test_log.md) for the full expected vs. actual test table and CLI transcript.
