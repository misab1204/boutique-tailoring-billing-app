# Progress Review Record — Boutique Tailoring & Alteration Billing App

**Course:** Introduction to Python Programming (`DBTE7556`)  
**Instructor:** Dr. C. Komathi Jeyakaran  
**Assessment:** CA4 | Python Application Project & Viva Voce (20 Marks)  
**Student:** Mis-ab Muhammed Unais (`PRN: 26030321018`)  
**Work Mode:** Individual  

---

## Phase-by-Phase Progress Summary

| Phase | Deadline (2026) | Status | Key Deliverables | Key Review Notes & Changes |
| --- | --- | --- | --- | --- |
| **Phase 1: Problem & Requirements** | Sun, 29 Nov EOD | Completed | `Boutique_Tailoring_Requirements_Sheet.docx`, `BoutiqueTailoringRequirementsSheetConcisev.docx`, `BoutiqueTailoringRequirementsSheetConcisev.pdf` | Defined problem statement, feature plan, input validation rules, `TailoringOrder`/`VIPTailoringOrder` hierarchy, Gradio wireframe, flowchart, and 4 planned test cases. |
| **Phase 2: Implementation & Testing** | Wed, 02 Dec EOD | Completed | `tailoring_billing.py` | Implemented OOP classes, `validate_price()` with `try/except ValueError`, 10% VIP discount at AED 100+, 5% VAT, and Markdown receipt. Simplified code to match Week 10 lab style (removed unused `sys` import, extra docstrings, and inline runner) and added interactive VIP/Standard customer type selection. |
| **Phase 3: Gradio & File Storage** | Fri, 04 Dec EOD | Completed | `tailoring_billing_gradio.ipynb`, `orders.json`, `requirements.txt` | Built reactive two-column Gradio 6 app (`gr.Blocks`, `gr.State`, `gr.Error`, `concurrency_id="order"`, `Soft` teal/slate theme). Added `Customer type` radio (`VIP`/`Standard`) so both classes are exercised; synced radio on `load_order()`. Removed `import os` and used `try/except (FileNotFoundError, json.JSONDecodeError)` in `read_saved_orders()`. |
| **Phase 4: Final Report & GitHub** | Mon, 07 Dec EOD | Completed | `Boutique_Tailoring_Final_Report.docx`, `Boutique_Tailoring_Final_Report.pdf`, `README.md`, `test_log.md`, `progress_record.md`, `progress.json` | Synced notebook Markdown docs to match code; executed 9 automated tests + CLI piped tests (all PASS); launched live Gradio 6 app to capture real labelled screenshots (error recovery, saved `T-101`, and full-restart reload from `orders.json`); compiled SIU-styled final report with AI-use declaration and Git history. |
| **Phase 5: Presentation & Viva** | Wed, 09 Dec | Pending | Live demo + presentation slides | Demonstrate normal/boundary billing, invalid price `"ten"` error recovery, and save/restart/load from `orders.json`. |

---

## Changes from Original Phase 1 Plan (Audit Trail)

1. **Customer Type Radio (`VIP` vs `Standard`)**: Added to Gradio UI (`gr.Radio`) and CLI so `TailoringOrder.discount()` (0%) and `VIPTailoringOrder.discount()` (10% at AED 100.00+) are both actively reachable and testable.
2. **File Handling without `os`**: Replaced file-existence check with `try / except (FileNotFoundError, json.JSONDecodeError)` inside `read_saved_orders()`.
3. **Helper Separation**: Separated `read_saved_orders()`, `write_saved_orders()`, and `build_cart_rows()` (plain `for` loop) from the 5 Gradio button handlers.
4. **Error Handling & Concurrency**: Switched validation failures to `gr.Error(...)` to protect `gr.State` and cart items, and serialized event clicks via `concurrency_id="order"`.
5. **Load Synchronization**: `load_order()` restores `customer_type` radio state alongside `order_state`, `status`, `cart`, and `receipt`.
