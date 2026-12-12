import pandas as pd


def normalize_phone(value: str) -> str | None:
    """Normalize phone numbers to digits and validate basic length."""
    if not isinstance(value, str):
        return None
    digits = "".join(ch for ch in value if ch.isdigit())
    if digits.startswith("0020"):
        digits = digits[4:]
    elif digits.startswith("20") and len(digits) > 11:
        digits = digits[2:]
    if len(digits) in (10, 11) and digits.startswith("0"):
        return digits
    return None


def clean_phone_dataset(input_csv: str, output_csv: str, output_xlsx: str) -> dict:
    df_raw = pd.read_csv(input_csv)
    col_name = "raw_entry" if "raw_entry" in df_raw.columns else df_raw.columns[0]

    df_raw["cleaned_phone"] = df_raw[col_name].apply(normalize_phone)
    df_valid = df_raw.dropna(subset=["cleaned_phone"]).copy()
    df_clean = df_valid.drop_duplicates(subset=["cleaned_phone"], keep="first").reset_index(drop=True)
    df_clean["id"] = df_clean.index + 1

    final_cols = ["id", "cleaned_phone"] + ([c for c in ["source"] if c in df_clean.columns])
    df_clean[final_cols].to_csv(output_csv, index=False, encoding="utf-8-sig")

    with pd.ExcelWriter(output_xlsx, engine="openpyxl") as writer:
        df_clean[final_cols].to_excel(writer, sheet_name="Cleaned_Data", index=False)

    return {
        "raw_count": len(df_raw),
        "valid_count": len(df_valid),
        "unique_count": len(df_clean),
        "removed_count": len(df_raw) - len(df_clean),
    }


if __name__ == "__main__":
    stats = clean_phone_dataset(
        "sample_raw_data.csv",
        "cleaned_output.csv",
        "cleaned_report.xlsx",
    )
    print("Cleaning completed:", stats)
