def extract_receipt_info(image_b64):
    # Mocked data based on filename patterns (example behavior)
    # You can keep your existing mock logic above if you have it.
    data = {
        "date": None,
        "amount": None,
        "vendor": None,
        "category": None,
    }

    # --- EXAMPLE MOCK LOGIC (keep or adjust to match your existing mock) ---
    # This block is illustrative; if your file already has logic, keep it.
    if "walmart" in image_b64.lower():
        data.update({"date": "10/17/2020", "amount": "27.27", "vendor": "WALL-MART-SUPERSTORE", "category": "Other"})
    elif "drive" in image_b64.lower():
        data.update({"date": "Wed Nov 06, 2019", "amount": "$43.83", "vendor": "Uber", "category": "Transport"})
    else:
        data.update({"date": "30/09/2025 20:15", "amount": "$51.30", "vendor": "DINEFINE RESTAURANT", "category": "Meals"})

    # --- SANITY CHECK (Step 5): normalize amount ---
    amt = data.get("amount")
    if isinstance(amt, str):
        amt = amt.replace("$", "").strip()
    try:
        data["amount"] = float(amt)
    except (TypeError, ValueError):
        data["amount"] = None

    return data
