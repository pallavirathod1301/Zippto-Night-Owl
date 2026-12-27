
# ============================================================
# PROJECT: ZIPPTO NIGHT OWL
# STAGE 1: DATA EXPLORATION
# PURPOSE: Understand the raw dataset before cleaning


# ------------------------------------------------------------
# 1. IMPORT REQUIRED LIBRARIES
# ------------------------------------------------------------

import pandas as pd
import numpy as np
import zipfile
import os


# ------------------------------------------------------------
# 2. DISPLAY PROJECT INFORMATION
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("             ZIPPTO NIGHT OWL PROJECT")
print("                DATA EXPLORATION")
print("=" * 60)


# ------------------------------------------------------------
# 3. DEFINE DATASET LOCATION
# ------------------------------------------------------------

zip_path = "data/raw/zippto_night_owl_v1.1.zip"

# Check whether ZIP file exists

if not os.path.exists(zip_path):

    print("\nERROR: Dataset ZIP file not found!")
    print("Expected location:", zip_path)
    print("Please check your folder structure.")

    exit()


# ------------------------------------------------------------
# 4. INSPECT FILES INSIDE THE ZIP
# ------------------------------------------------------------

print("\n1. FILES AVAILABLE INSIDE ZIP")
print("-" * 60)

with zipfile.ZipFile(zip_path, "r") as zip_ref:

    files = zip_ref.namelist()

    for file in files:
        print(file)


# ------------------------------------------------------------
# 5. LOAD MAIN ORDERS DATASET
# ------------------------------------------------------------

print("\n2. LOADING ORDERS DATASET")
print("-" * 60)

with zipfile.ZipFile(zip_path, "r") as zip_ref:

    with zip_ref.open("orders.csv") as file:

        orders = pd.read_csv(file)

print("Orders dataset loaded successfully!")


# ------------------------------------------------------------
# 6. CHECK DATASET DIMENSIONS
# ------------------------------------------------------------

print("\n3. DATASET DIMENSIONS")
print("-" * 60)

rows, columns = orders.shape

print("Total Rows:", rows)
print("Total Columns:", columns)


# ------------------------------------------------------------
# 7. CHECK COLUMN NAMES
# ------------------------------------------------------------

print("\n4. COLUMN NAMES")
print("-" * 60)

for index, column in enumerate(orders.columns, start=1):

    print(index, "-", column)


# ------------------------------------------------------------
# 8. DISPLAY FIRST FIVE RECORDS
# ------------------------------------------------------------

print("\n5. FIRST FIVE RECORDS")
print("-" * 60)

print(orders.head())


# ------------------------------------------------------------
# 9. DISPLAY LAST FIVE RECORDS
# ------------------------------------------------------------

print("\n6. LAST FIVE RECORDS")
print("-" * 60)

print(orders.tail())


# ------------------------------------------------------------
# 10. CHECK DATA TYPES AND NON-MISSING VALUES
# ------------------------------------------------------------

print("\n7. DATASET INFORMATION")
print("-" * 60)

orders.info()


# ------------------------------------------------------------
# 11. CHECK MISSING VALUES
# ------------------------------------------------------------

print("\n8. MISSING VALUES")
print("-" * 60)

missing_values = orders.isnull().sum()

print(missing_values)

print("\nTotal Missing Values:",
      missing_values.sum())


# ------------------------------------------------------------
# 12. CHECK DUPLICATE RECORDS
# ------------------------------------------------------------

print("\n9. DUPLICATE RECORDS")
print("-" * 60)

duplicate_count = orders.duplicated().sum()

print("Total Exact Duplicate Rows:",
      duplicate_count)


# ------------------------------------------------------------
# 13. CHECK UNIQUE VALUES
# ------------------------------------------------------------

print("\n10. UNIQUE VALUES IN IMPORTANT COLUMNS")
print("-" * 60)

important_columns = [
    "order_id",
    "customer_id",
    "store_id",
    "rider_id",
    "city",
    "status"
]

for column in important_columns:

    if column in orders.columns:

        print(
            column,
            ":",
            orders[column].nunique()
        )


# ------------------------------------------------------------
# 14. CHECK ORDER STATUS DISTRIBUTION
# ------------------------------------------------------------

print("\n11. ORDER STATUS DISTRIBUTION")
print("-" * 60)

if "status" in orders.columns:

    print(orders["status"].value_counts(dropna=False))


# ------------------------------------------------------------
# 15. CHECK CITY DISTRIBUTION
# ------------------------------------------------------------

print("\n12. CITY DISTRIBUTION")
print("-" * 60)

if "city" in orders.columns:

    print(orders["city"].value_counts(dropna=False))


# ------------------------------------------------------------
# 16. CHECK NUMERICAL SUMMARY
# ------------------------------------------------------------

print("\n13. NUMERICAL DATA SUMMARY")
print("-" * 60)

print(orders.describe())


# ------------------------------------------------------------
# 17. CHECK RAW TIMESTAMP EXAMPLES
# ------------------------------------------------------------

print("\n14. TIMESTAMP EXAMPLES")
print("-" * 60)

if "created_at" in orders.columns:

    print(orders["created_at"].head(10))


# ------------------------------------------------------------
# 18. FINAL SUMMARY
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("             EXPLORATION SUMMARY")
print("=" * 60)

print("Dataset Name       : orders.csv")
print("Total Rows         :", rows)
print("Total Columns      :", columns)
print("Missing Values     :", missing_values.sum())
print("Exact Duplicates   :", duplicate_count)
print("Unique Order IDs   :", orders["order_id"].nunique())

print("\nDATA EXPLORATION COMPLETED!")
print("=" * 60)


# ------------------------------------------------------------
# 19. ADDITIONAL DATA INVESTIGATION
# ------------------------------------------------------------

print("\n15. CHECK GMV VALUES")
print("-" * 60)

print("Negative GMV records:",
      (orders["gmv"] < 0).sum())

print("Zero GMV records:",
      (orders["gmv"] == 0).sum())

print("Positive GMV records:",
      (orders["gmv"] > 0).sum())


print("\n16. CHECK TEST ORDERS")
print("-" * 60)

print(orders["is_test"].value_counts())


print("\n17. CHECK SOURCE SYSTEM")
print("-" * 60)

print(orders["source_system"].value_counts())


print("\n18. CHECK REPEATED ORDER IDs")
print("-" * 60)

print(
    "Rows with repeated order IDs:",
    orders["order_id"].duplicated(keep=False).sum()
)

print(
    "Excess order ID occurrences:",
    orders["order_id"].duplicated().sum()
)


print("\n19. CHECK TIMESTAMP FORMATS")
print("-" * 60)

print("Timestamps ending in Z:",
      orders["created_at"].str.endswith("Z").sum())

print("Other timestamp formats:",
      (~orders["created_at"].str.endswith("Z")).sum())


# ============================================================
# ADDITIONAL DATA INVESTIGATION
# ============================================================

print("\n15. GMV INVESTIGATION")
print("-" * 60)

print("Negative GMV:", (orders["gmv"] < 0).sum())
print("Zero GMV:", (orders["gmv"] == 0).sum())
print("Positive GMV:", (orders["gmv"] > 0).sum())


print("\n16. TEST ORDER INVESTIGATION")
print("-" * 60)

print(orders["is_test"].value_counts())


print("\n17. SOURCE SYSTEM INVESTIGATION")
print("-" * 60)

print(orders["source_system"].value_counts())


print("\n18. REPEATED ORDER ID INVESTIGATION")
print("-" * 60)

print("Repeated ID rows:",
      orders["order_id"].duplicated(keep=False).sum())

print("Excess ID occurrences:",
      orders["order_id"].duplicated().sum())


print("\n19. TIMESTAMP INVESTIGATION")
print("-" * 60)

utc_count = orders["created_at"].str.endswith("Z").sum()

print("UTC timestamps:", utc_count)
print("Other timestamps:", len(orders) - utc_count)


print("\nADDITIONAL INVESTIGATION COMPLETED!")


# ============================================================
# 19. ADDITIONAL DATA INVESTIGATION
# ============================================================

print("\n19. GMV INVESTIGATION")
print("-" * 60)

print("Negative GMV:",
      (orders["gmv"] < 0).sum())

print("Zero GMV:",
      (orders["gmv"] == 0).sum())

print("Positive GMV:",
      (orders["gmv"] > 0).sum())


print("\n20. TEST ORDER INVESTIGATION")
print("-" * 60)

print(orders["is_test"].value_counts())


print("\n21. SOURCE SYSTEM INVESTIGATION")
print("-" * 60)

print(orders["source_system"].value_counts())


print("\n22. REPEATED ORDER ID INVESTIGATION")
print("-" * 60)

print("Repeated ID rows:",
      orders["order_id"].duplicated(keep=False).sum())

print("Excess ID occurrences:",
      orders["order_id"].duplicated().sum())


print("\n23. TIMESTAMP INVESTIGATION")
print("-" * 60)

utc_count = orders["created_at"].str.endswith("Z").sum()

print("UTC timestamps:", utc_count)

print("Other timestamps:",
      len(orders) - utc_count)


print("\nADDITIONAL INVESTIGATION COMPLETED!")


# ============================================================
# 24. INVESTIGATING REPEATED ORDER IDS
# ============================================================

print("\n24. ORDER STATUS AND GMV RELATIONSHIP")
print("-" * 60)

print(pd.crosstab(
    orders["status"],
    orders["gmv"] < 0,
    margins=True
))


print("\n25. REPEATED ORDER ID EXAMPLES")
print("-" * 60)

repeated_orders = orders[
    orders["order_id"].duplicated(keep=False)
]

print(
    repeated_orders[
        ["order_id", "status", "gmv", "customer_id"]
    ].head(20)
)


print("\n26. REPEATED ORDER ID STATUS COMBINATIONS")
print("-" * 60)

status_combinations = (
    repeated_orders
    .groupby("order_id")["status"]
    .agg(lambda x: ", ".join(sorted(set(x))))
)

print(status_combinations.value_counts())


print("\n27. TEST ORDERS BY STATUS")
print("-" * 60)

print(pd.crosstab(
    orders["is_test"],
    orders["status"]
))


print("\nINVESTIGATION COMPLETED!")


# ============================================================
# 28. DETAILED DUPLICATE INVESTIGATION
# ============================================================

print("\n28. DUPLICATE INVESTIGATION")
print("-" * 60)

# Find IDs that occur more than once
duplicate_id_counts = (
    orders["order_id"]
    .value_counts()
)

repeated_ids = duplicate_id_counts[
    duplicate_id_counts > 1
]

print("Number of repeated order IDs:",
      len(repeated_ids))

print("\nRepeated ID frequency:")
print(repeated_ids.value_counts().sort_index())


# ------------------------------------------------------------
# 29. CHECK EXACT DUPLICATES
# ------------------------------------------------------------

print("\n29. EXACT DUPLICATE CHECK")
print("-" * 60)

exact_duplicates = orders[
    orders.duplicated(keep=False)
]

print("Rows belonging to exact duplicate groups:",
      len(exact_duplicates))

print("Excess exact duplicate rows:",
      orders.duplicated().sum())


# ------------------------------------------------------------
# 30. INSPECT NON-IDENTICAL REPEATED IDS
# ------------------------------------------------------------

print("\n30. NON-IDENTICAL REPEATED ID EXAMPLES")
print("-" * 60)

repeated_records = orders[
    orders["order_id"].isin(repeated_ids.index)
]

# Remove exact duplicate copies for this comparison only
unique_repeated_records = repeated_records.drop_duplicates()

# Show records that remain after exact duplicates are removed
print(
    unique_repeated_records[
        [
            "order_id",
            "customer_id",
            "status",
            "gmv",
            "discount",
            "created_at"
        ]
    ].head(30).to_string(index=False)
)


# ------------------------------------------------------------
# 31. CHECK WHETHER REPEATED IDS HAVE DIFFERENT VALUES
# ------------------------------------------------------------

print("\n31. REPEATED ID VALIDATION")
print("-" * 60)

different_record_counts = (
    unique_repeated_records
    .groupby("order_id")
    .size()
)

print("Repeated IDs with multiple distinct records:",
      (different_record_counts > 1).sum())

print("\nDistinct records per repeated ID:")
print(different_record_counts.value_counts().sort_index())


print("\nDUPLICATE INVESTIGATION COMPLETED!")

# 32. INSPECT NON-IDENTICAL REPEATED ORDER IDs

# Find IDs that have more than one distinct record
different_ids = different_record_counts[
    different_record_counts > 1
].index

# Extract all records belonging to those IDs
different_id_records = unique_repeated_records[
    unique_repeated_records["order_id"].isin(different_ids)
]

print("\n32. NON-IDENTICAL REPEATED ORDER RECORDS")

print(
    different_id_records[
        [
            "order_id",
            "customer_id",
            "store_id",
            "status",
            "gmv",
            "discount",
            "created_at",
            "source_system"
        ]
    ].head(30).to_string(index=False)
)

# 33. COMPARE BOTH RECORDS FOR REPEATED ORDER IDs

sample_ids = list(different_ids[:10])

comparison = (
    different_id_records[
        different_id_records["order_id"].isin(sample_ids)
    ]
    .sort_values("order_id")
)

print("\n33. SIDE-BY-SIDE DUPLICATE COMPARISON")

print(
    comparison[
        [
            "order_id",
            "customer_id",
            "store_id",
            "status",
            "gmv",
            "discount",
            "delivery_fee",
            "created_at",
            "source_system",
            "is_test"
        ]
    ].to_string(index=False)
)

# 34. VALIDATE CROSS-SYSTEM DUPLICATE RECORDS

# Convert both timestamp formats into UTC
def convert_to_utc(value):
    timestamp = pd.Timestamp(value)

    if timestamp.tzinfo is None:
        # Timestamp without Z is treated as IST
        timestamp = timestamp.tz_localize("Asia/Kolkata")
    else:
        timestamp = timestamp.tz_convert("UTC")

    return timestamp.tz_convert("UTC")


different_id_records = different_id_records.copy()

different_id_records["created_at_utc"] = (
    different_id_records["created_at"].apply(convert_to_utc)
)

# Columns that should match between duplicate representations
comparison_columns = [
    "customer_id",
    "store_id",
    "rider_id",
    "city",
    "status",
    "gmv",
    "discount",
    "delivery_fee",
    "promo_code",
    "promised_minutes",
    "delivered_minutes",
    "is_test"
]

validation_results = []

for order_id, group in different_id_records.groupby("order_id"):

    business_details_match = all(
        group[column].nunique(dropna=False) == 1
        for column in comparison_columns
    )

    timestamps_match = (
        group["created_at_utc"].nunique() == 1
    )

    source_systems_match = (
        set(group["source_system"]) == {"app", "legacy_pos"}
    )

    validation_results.append({
        "order_id": order_id,
        "business_details_match": business_details_match,
        "timestamps_match": timestamps_match,
        "source_systems_match": source_systems_match
    })

validation_df = pd.DataFrame(validation_results)

print("\n34. CROSS-SYSTEM DUPLICATE VALIDATION")
print("Total IDs checked:", len(validation_df))

print("\nBusiness details match:")
print(validation_df["business_details_match"].value_counts())

print("\nTimestamps match after UTC conversion:")
print(validation_df["timestamps_match"].value_counts())

print("\nSource systems are app + legacy_pos:")
print(validation_df["source_systems_match"].value_counts())

print("\nAll three conditions match:")
print(
    (
        validation_df["business_details_match"]
        & validation_df["timestamps_match"]
        & validation_df["source_systems_match"]
    ).value_counts()
)

# 35. INVESTIGATE BUSINESS FIELD DIFFERENCES

failed_ids = validation_df.loc[
    ~validation_df["business_details_match"],
    "order_id"
]

failed_records = different_id_records[
    different_id_records["order_id"].isin(failed_ids)
]

columns_to_check = [
    "customer_id",
    "store_id",
    "rider_id",
    "city",
    "status",
    "gmv",
    "discount",
    "delivery_fee",
    "promo_code",
    "promised_minutes",
    "delivered_minutes",
    "is_test"
]

difference_counts = {}

for column in columns_to_check:
    differences = (
        failed_records.groupby("order_id")[column]
        .nunique(dropna=False)
    )

    difference_counts[column] = (
        differences > 1
    ).sum()

print("\n35. COLUMN-WISE DIFFERENCE COUNTS")

for column, count in difference_counts.items():
    print(f"{column}: {count}")

    # 36. INVESTIGATE CITY DIFFERENCES

city_mismatch = (
    different_id_records[
        different_id_records["order_id"].isin(failed_ids)
    ][["order_id", "store_id", "city"]]
    .sort_values("order_id")
)

print("\n36. CITY MISMATCH EXAMPLES")

print(city_mismatch.head(40).to_string(index=False))

print("\nCITY LABELS IN MISMATCHED RECORDS")

print(city_mismatch["city"].value_counts())

# 37. INSPECT STORE MASTER DATA

with zipfile.ZipFile(zip_path, "r") as z:
    stores = pd.read_csv(z.open("stores.csv"))

print("\n37. STORE MASTER COLUMNS")
print(stores.columns.tolist())

print("\nSTORE MASTER FIRST 10 RECORDS")
print(stores.head(10).to_string(index=False))

print("\nSTORE MASTER CITY DISTRIBUTION")
if "city" in stores.columns:
    print(stores["city"].value_counts(dropna=False))

    # 38. STANDARDIZE CITY USING STORE MASTER

# Create a mapping from store ID to official city
store_city_mapping = stores.set_index("store_id")["city"]

# Create a new standardized city column
orders["city_clean"] = orders["store_id"].map(store_city_mapping)

print("\n38. CITY STANDARDIZATION")
print("Original city labels:")
print(orders["city"].value_counts())

print("\nStandardized city labels:")
print(orders["city_clean"].value_counts())

# Check whether any store IDs failed to match
print("\nMissing standardized city values:")
print(orders["city_clean"].isna().sum())

# Compare original and standardized city values
print("\nRecords where city was corrected:")
print((orders["city"] != orders["city_clean"]).sum())

# 39. READ DATASET INSTRUCTIONS

with zipfile.ZipFile(zip_path, "r") as z:

    print("\n39. DATASET README")
    print("=" * 60)

    readme = z.read("README.md").decode("utf-8")
    print(readme)

    print("\n40. BUSINESS QUESTIONS")
    print("=" * 60)

    questions = z.read("questions.md").decode("utf-8")
    print(questions)

    # 41. CONVERT ALL TIMESTAMPS TO IST

def convert_to_ist(value):

    timestamp = pd.Timestamp(value)

    if timestamp.tzinfo is None:
        # No timezone information: treat as IST
        timestamp = timestamp.tz_localize("Asia/Kolkata")

    else:
        # Timezone-aware timestamp: convert to IST
        timestamp = timestamp.tz_convert("Asia/Kolkata")

    return timestamp


orders["created_at_ist"] = orders["created_at"].apply(convert_to_ist)


print("\n41. IST TIMESTAMP CONVERSION")

print("\nOriginal timestamps:")
print(orders["created_at"].head(10))

print("\nConverted IST timestamps:")
print(orders["created_at_ist"].head(10))

print("\nMissing IST timestamps:")
print(orders["created_at_ist"].isna().sum())


# 42. VALIDATE REPEATED ORDER IDs AFTER IST CONVERSION

duplicate_ist = orders[
    orders["order_id"].duplicated(keep=False)
].copy()

duplicate_timestamp_check = (
    duplicate_ist
    .groupby("order_id")["created_at_ist"]
    .nunique()
)

print("\n42. DUPLICATE TIMESTAMP VALIDATION")
print("----------------------------------------")

print("\nNumber of repeated order IDs:")
print(len(duplicate_timestamp_check))

print("\nNumber of unique timestamps per repeated order ID:")
print(duplicate_timestamp_check.value_counts().sort_index())

print("\nRepeated IDs with matching timestamps:")
print((duplicate_timestamp_check == 1).sum())

print("\nRepeated IDs with different timestamps:")
print((duplicate_timestamp_check > 1).sum())


# 43. VALIDATE DUPLICATES AFTER STANDARDIZATION

# Create a temporary comparison dataset
comparison = orders.copy()

# Remove source-specific differences from comparison
comparison = comparison.drop(
    columns=["created_at", "city", "source_system"]
)

# Use standardized city and IST timestamp
comparison["city_clean"] = orders["city_clean"]
comparison["created_at_ist"] = orders["created_at_ist"]

# Check how many unique records remain for each order ID
records_per_order = (
    comparison
    .drop_duplicates()
    .groupby("order_id")
    .size()
)

print("\n43. DUPLICATE VALIDATION AFTER STANDARDIZATION")
print("----------------------------------------")

print("\nUnique records per order ID:")
print(records_per_order.value_counts().sort_index())

print("\nOrder IDs with only one unique record:")
print((records_per_order == 1).sum())

print("\nOrder IDs with multiple unique records:")
print((records_per_order > 1).sum())


# 44. CREATE CLEANED ORDERS DATASET

# Keep the original orders dataset unchanged.
# Use standardized city and IST timestamp.
orders_clean = orders.copy()

orders_clean["city"] = orders_clean["city_clean"]
orders_clean["created_at"] = orders_clean["created_at_ist"]

# Remove helper column because city is now standardized
orders_clean = orders_clean.drop(columns=["city_clean"])

# Remove duplicate representations of the same order
orders_clean = orders_clean.drop_duplicates(
    subset=["order_id"],
    keep="first"
).copy()

print("\n44. CLEANED DATASET SUMMARY")
print("----------------------------------------")

print("Original rows:", len(orders))
print("Cleaned rows:", len(orders_clean))
print("Rows removed:", len(orders) - len(orders_clean))

print("\nUnique order IDs:", orders_clean["order_id"].nunique())

print("\nRemaining duplicate order IDs:")
print(orders_clean["order_id"].duplicated().sum())

print("\nStatus distribution after cleaning:")
print(orders_clean["status"].value_counts())

print("\nCity distribution after cleaning:")
print(orders_clean["city"].value_counts())

# ============================================================
# 45. REMOVE TEST ORDERS
# ============================================================

print("\n45. REMOVE TEST ORDERS")
print("-" * 60)

# Keep only real orders
orders_analysis = orders_clean[
    orders_clean["is_test"] == False
].copy()

print("Rows before removing test orders:", len(orders_clean))
print("Test rows removed:", len(orders_clean) - len(orders_analysis))
print("Rows after removing test orders:", len(orders_analysis))

print("\nStatus distribution after removing test orders:")
print(orders_analysis["status"].value_counts())

print("\nTest order check:")
print(orders_analysis["is_test"].value_counts())

print("\nRemaining duplicate order IDs:")
print(orders_analysis["order_id"].duplicated().sum())

# ============================================================
# 46. INVESTIGATE REFUND ORDER IDS
# ============================================================

print("\n46. REFUND ORDER ID INVESTIGATION")
print("-" * 60)

# Separate refunded records
refunds = orders_analysis[
    orders_analysis["status"] == "REFUNDED"
].copy()

# Separate delivered records
delivered_orders = orders_analysis[
    orders_analysis["status"] == "DELIVERED"
].copy()

print("Refund records:", len(refunds))
print("Delivered records:", len(delivered_orders))

print("\nFirst 15 refund IDs:")
print(refunds[["order_id", "customer_id", "gmv", "created_at"]].head(15))

# Check refund ID suffix
refunds["has_R_suffix"] = refunds["order_id"].str.endswith("-R")

print("\nRefund IDs ending in -R:")
print(refunds["has_R_suffix"].value_counts())

# Create possible original order IDs
refunds["possible_original_id"] = (
    refunds["order_id"].str.replace(r"-R$", "", regex=True)
)

print("\nExamples of possible original order IDs:")
print(
    refunds[
        ["order_id", "possible_original_id", "customer_id", "gmv"]
    ].head(15)
)

# Check whether original IDs exist among delivered orders
delivered_ids = set(delivered_orders["order_id"])

refunds["original_found"] = refunds["possible_original_id"].isin(
    delivered_ids
)

print("\nPossible original order found among delivered orders:")
print(refunds["original_found"].value_counts())

# ============================================================
# 47. VALIDATE REFUND AND ORIGINAL ORDER MATCH
# ============================================================

print("\n47. REFUND AND ORIGINAL ORDER VALIDATION")
print("-" * 60)

# Keep the original order information
original_orders = delivered_orders[
    ["order_id", "customer_id", "gmv", "city", "created_at"]
].copy()

# Rename columns for clarity
original_orders = original_orders.rename(columns={
    "order_id": "original_order_id",
    "customer_id": "original_customer_id",
    "gmv": "original_gmv"
})

# Merge refund records with their original orders
refund_validation = refunds.merge(
    original_orders,
    left_on="possible_original_id",
    right_on="original_order_id",
    how="left"
)

# Check whether customer IDs match
refund_validation["customer_match"] = (
    refund_validation["customer_id"] ==
    refund_validation["original_customer_id"]
)

print("Total refund records:", len(refund_validation))

print("\nCustomer ID match results:")
print(refund_validation["customer_match"].value_counts(dropna=False))

print("\nMissing original orders:")
print(refund_validation["original_order_id"].isna().sum())

print("\nRefunds greater than original order GMV:")
print(
    (
        refund_validation["gmv"].abs() >
        refund_validation["original_gmv"]
    ).sum()
)

print("\nSample matched records:")
print(
    refund_validation[
        [
            "order_id",
            "original_order_id",
            "customer_id",
            "original_customer_id",
            "gmv",
            "original_gmv",
            "customer_match"
        ]
    ].head(10)
)


# ============================================================
# 48. CREATE VALIDATED REFUND DATASET
# ============================================================

# Keep the original order information needed for analysis
original_orders = delivered_orders[
    [
        "order_id",
        "customer_id",
        "city",
        "created_at",
        "gmv"
    ]
].copy()

# Rename columns to distinguish original order information
original_orders = original_orders.rename(columns={
    "order_id": "original_order_id",
    "city": "original_city",
    "created_at": "original_created_at",
    "gmv": "original_gmv"
})

# Connect each refund to its original order
refunds_clean = refunds.merge(
    original_orders,
    left_on="possible_original_id",
    right_on="original_order_id",
    how="left"
)

# Use the original order's timestamp and city
refunds_clean["order_city"] = refunds_clean["original_city"]
refunds_clean["order_created_at_ist"] = (
    refunds_clean["original_created_at"]
)

# Validation
print("\n48. VALIDATED REFUND DATASET")
print("-" * 60)

print("Total refund records:", len(refunds_clean))

print(
    "Refunds without original order:",
    refunds_clean["original_order_id"].isna().sum()
)

print(
    "Missing original order timestamps:",
    refunds_clean["order_created_at_ist"].isna().sum()
)

print("\nRefunds by original order city:")
print(refunds_clean["order_city"].value_counts())

print("\nSample records:")
print(
    refunds_clean[
        [
            "order_id",
            "original_order_id",
            "order_city",
            "order_created_at_ist",
            "gmv",
            "original_gmv"
        ]
    ].head(10)
)


# ============================================================
# 49. PREPARE DELIVERED ORDERS FOR BUSINESS ANALYSIS
# ============================================================

# Keep only genuine delivered orders
analysis_orders = orders_analysis[
    orders_analysis["status"] == "DELIVERED"
].copy()

# Keep only orders since Night Owl launch
launch_date = pd.Timestamp(
    "2026-09-28 00:00:00",
    tz="Asia/Kolkata"
)

analysis_orders = analysis_orders[
    analysis_orders["created_at"] >= launch_date
].copy()

# Classify orders as night or day
analysis_orders["time_period"] = "Day"

analysis_orders.loc[
    (
        analysis_orders["created_at"].dt.hour >= 0
    ) &
    (
        analysis_orders["created_at"].dt.hour < 4
    ),
    "time_period"
] = "Night"

# Display results
print("\n49. BUSINESS ANALYSIS DATASET")
print("-" * 60)

print("Delivered orders since launch:", len(analysis_orders))

print("\nOrders by time period:")
print(analysis_orders["time_period"].value_counts())

print("\nOrders by city:")
print(analysis_orders["city"].value_counts())

print("\nDate range:")
print("Start:", analysis_orders["created_at"].min())
print("End:", analysis_orders["created_at"].max())

print("\nMissing timestamps:")
print(analysis_orders["created_at"].isna().sum())


# ============================================================
# 50. QUESTION 1 - TOTAL DELIVERED ORDERS
# ============================================================

total_delivered_orders = orders_analysis[
    orders_analysis["status"] == "DELIVERED"
].copy()

print("\n50. QUESTION 1 - TOTAL DELIVERED ORDERS")
print("-" * 60)

print(
    "Total delivered orders after cleaning:",
    len(total_delivered_orders)
)

print(
    "Unique delivered order IDs:",
    total_delivered_orders["order_id"].nunique()
)

# ============================================================
# 51. QUESTION 2 - NET GMV BY CITY
# ============================================================

# Step 1: Calculate delivered GMV by city since launch

delivered_gmv_city = (
    analysis_orders
    .groupby("city")["gmv"]
    .sum()
)

# Step 2: Select refunds linked to orders since launch

refunds_since_launch = refunds_clean[
    refunds_clean["order_created_at_ist"] >= launch_date
].copy()

# Step 3: Calculate refund amount by original order city

refund_gmv_city = (
    refunds_since_launch
    .groupby("order_city")["gmv"]
    .sum()
    .abs()
)

# Step 4: Combine delivered GMV and refund amounts

net_gmv_city = pd.DataFrame({
    "delivered_gmv": delivered_gmv_city,
    "refunded_gmv": refund_gmv_city
}).fillna(0)

# Step 5: Calculate net GMV

net_gmv_city["net_gmv"] = (
    net_gmv_city["delivered_gmv"]
    - net_gmv_city["refunded_gmv"]
)

# Step 6: Rank cities

net_gmv_city = net_gmv_city.sort_values(
    by="net_gmv",
    ascending=False
)

print("\n51. QUESTION 2 - NET GMV BY CITY")
print("-" * 60)

print(net_gmv_city.round(2))

# ============================================================
# 52. QUESTION 3 - NIGHT ORDER SHARE
# ============================================================

total_orders_since_launch = len(analysis_orders)

night_orders = analysis_orders[
    analysis_orders["time_period"] == "Night"
]

day_orders = analysis_orders[
    analysis_orders["time_period"] == "Day"
]

night_share = (
    len(night_orders) / total_orders_since_launch
) * 100

day_share = (
    len(day_orders) / total_orders_since_launch
) * 100

print("\n52. QUESTION 3 - NIGHT ORDER SHARE")
print("-" * 60)

print("Total delivered orders:", total_orders_since_launch)
print("Night orders:", len(night_orders))
print("Day orders:", len(day_orders))

print(f"Night order share: {night_share:.2f}%")
print(f"Day order share: {day_share:.2f}%")

# ============================================================
# 53. QUESTION 4 - AVERAGE ORDER VALUE (AOV)
# ============================================================

night_gmv = night_orders["gmv"].sum()
day_gmv = day_orders["gmv"].sum()

night_aov = night_gmv / len(night_orders)
day_aov = day_gmv / len(day_orders)

print("\n53. QUESTION 4 - AVERAGE ORDER VALUE")
print("-" * 60)

print("Night GMV:", round(night_gmv, 2))
print("Day GMV:", round(day_gmv, 2))

print("Night orders:", len(night_orders))
print("Day orders:", len(day_orders))

print(f"Night AOV: Rs. {night_aov:.2f}")
print(f"Day AOV: Rs. {day_aov:.2f}")

# ============================================================
# 54. QUESTION 5 - ON-TIME DELIVERY PERCENTAGE
# ============================================================

# Check whether each order was delivered on time
analysis_orders["on_time"] = (
    analysis_orders["delivered_minutes"]
    <= analysis_orders["promised_minutes"]
)

# Separate night and day orders
night_orders = analysis_orders[
    analysis_orders["time_period"] == "Night"
]

day_orders = analysis_orders[
    analysis_orders["time_period"] == "Day"
]

# Calculate on-time percentages
night_on_time_count = night_orders["on_time"].sum()
day_on_time_count = day_orders["on_time"].sum()

night_on_time_percentage = (
    night_on_time_count / len(night_orders)
) * 100

day_on_time_percentage = (
    day_on_time_count / len(day_orders)
) * 100

print("\n54. QUESTION 5 - ON-TIME DELIVERY")
print("-" * 60)

print("Night orders:", len(night_orders))
print("Night on-time deliveries:", night_on_time_count)
print(f"Night on-time percentage: {night_on_time_percentage:.2f}%")

print()

print("Day orders:", len(day_orders))
print("Day on-time deliveries:", day_on_time_count)
print(f"Day on-time percentage: {day_on_time_percentage:.2f}%")


# 55. COST AND EXPERIMENT DATA INSPECTION

import json
import pandas as pd

# Load cost sheet
with open("data/raw/cost_sheet.json", "r") as file:
    cost_sheet = json.load(file)

# Load rider cost CSV
cost_rider_by_hour = pd.read_csv(
    "data/raw/cost_rider_by_hour.csv"
)

# Display cost information
print("\nCOST SHEET:")
print(cost_sheet)

print("\nRIDER COST BY HOUR:")
print(cost_rider_by_hour.head(10))

print("\nRIDER COST COLUMNS:")
print(cost_rider_by_hour.columns.tolist())

# ============================================================
# 58. QUESTION 8 - NIGHT REPEAT RATE
# ============================================================

night_customer_orders = (
    night_orders.groupby("customer_id")["order_id"]
    .nunique()
)

total_night_customers = len(night_customer_orders)

repeat_night_customers = (
    night_customer_orders >= 2
).sum()

night_repeat_rate = (
    repeat_night_customers / total_night_customers
) * 100

print("\n58. QUESTION 8 - NIGHT REPEAT RATE")
print("-" * 60)

print("Customers with at least one night order:",
      total_night_customers)

print("Customers with 2 or more night orders:",
      repeat_night_customers)

print(f"Night repeat rate: {night_repeat_rate:.2f}%")

# ============================================================
# 59. QUESTION 9 - REFUND RATE
# ============================================================

refunds_since_launch = refunds_clean[
    refunds_clean["order_created_at_ist"] >= launch_date
].copy()

refunds_since_launch["time_period"] = "Day"

refunds_since_launch.loc[
    refunds_since_launch["order_created_at_ist"].dt.hour < 4,
    "time_period"
] = "Night"

# Calculate original GMV and refunded GMV
refund_summary = (
    refunds_since_launch.groupby("time_period")
    .agg(
        refunded_gmv=("gmv", lambda x: x.abs().sum())
    )
)

order_gmv_summary = (
    analysis_orders.groupby("time_period")
    .agg(
        total_gmv=("gmv", "sum")
    )
)

refund_summary = refund_summary.join(order_gmv_summary)

refund_summary["refund_rate"] = (
    refund_summary["refunded_gmv"]
    / refund_summary["total_gmv"]
) * 100

print("\n59. QUESTION 9 - REFUND RATE")
print("-" * 60)

print(refund_summary.round(2))

# ============================================================
# 60. QUESTION 10 - DUPLICATE ROWS REMOVED
# ============================================================

original_rows = len(orders)

cleaned_rows = len(orders_clean)

duplicate_rows_removed = original_rows - cleaned_rows

print("\n60. QUESTION 10 - DUPLICATE ROWS REMOVED")
print("-" * 60)

print("Original rows:", original_rows)
print("Cleaned rows:", cleaned_rows)
print("Duplicate rows removed:", duplicate_rows_removed)

# 61. QUESTION 11 - RAW UTC TIMESTAMPS

# Use the original orders dataframe, before cleaning
utc_rows = orders[
    orders["created_at"].astype(str).str.endswith("Z")
].copy()

utc_timestamp_count = len(utc_rows)

print("\n61. QUESTION 11 - RAW UTC TIMESTAMPS")
print("-" * 50)

print("Total raw rows:", len(orders))
print("Rows with UTC timestamps:", utc_timestamp_count)

print(
    "Percentage of raw rows with UTC timestamps:",
    round((utc_timestamp_count / len(orders)) * 100, 2),
    "%"
)

# 62. QUESTION 12 - NIGHT FREE DELIVERY EXPERIMENT

# Load experiment assignment data
experiment_assignment = pd.read_csv(
    "data/raw/experiment_assignment.csv"
)

# Check experiment group distribution
print("\n62. QUESTION 12 - EXPERIMENT ANALYSIS")
print("-" * 55)

print("\nEXPERIMENT GROUP DISTRIBUTION:")
print(
    experiment_assignment["experiment_group"].value_counts()
)

# Check unique assigned customers
print("\nTotal assigned customers:")
print(experiment_assignment["customer_id"].nunique())

# Count night orders per customer
night_orders_per_customer = (
    night_orders.groupby("customer_id")["order_id"]
    .nunique()
    .reset_index()
)

night_orders_per_customer.columns = [
    "customer_id",
    "night_orders"
]

# Merge assignments with night orders
experiment_results = experiment_assignment.merge(
    night_orders_per_customer,
    on="customer_id",
    how="left"
)

# Customers with no night orders should count as zero
experiment_results["night_orders"] = (
    experiment_results["night_orders"].fillna(0)
)

# Calculate results for both groups
experiment_summary = (
    experiment_results.groupby("experiment_group")
    .agg(
        assigned_users=("customer_id", "nunique"),
        total_night_orders=("night_orders", "sum")
    )
)

experiment_summary["night_orders_per_user"] = (
    experiment_summary["total_night_orders"]
    / experiment_summary["assigned_users"]
)

# Calculate percentage lift
free_delivery_rate = experiment_summary.loc[
    "free_delivery", "night_orders_per_user"
]

control_rate = experiment_summary.loc[
    "control", "night_orders_per_user"
]

percentage_lift = (
    (free_delivery_rate - control_rate)
    / control_rate
) * 100

# Display results
print("\nEXPERIMENT RESULTS:")
print(experiment_summary)

print("\nFREE DELIVERY GROUP:")
print(round(free_delivery_rate, 4))

print("\nCONTROL GROUP:")
print(round(control_rate, 4))

print("\nPERCENTAGE LIFT:")
print(round(percentage_lift, 2), "%")

# 63. CONTRIBUTION MARGIN - COST INSPECTION

print("\n63. CONTRIBUTION MARGIN - COST INSPECTION")
print("-" * 55)

# Load complete rider cost data
rider_cost = pd.read_csv(
    "data/raw/cost_rider_by_hour.csv"
)

# Display complete rider cost schedule
print("\nCOMPLETE RIDER COST BY HOUR:")
print(rider_cost.to_string(index=False))

# Display night-enabled stores
night_enabled_stores = stores[
    stores["night_enabled"] == True
].copy()

print("\nNIGHT-ENABLED STORES:")
print(
    night_enabled_stores[
        ["store_id", "city", "night_enabled"]
    ].to_string(index=False)
)

# Count night-enabled stores by city
print("\nNIGHT-ENABLED STORES BY CITY:")
print(
    night_enabled_stores.groupby("city")["store_id"].nunique()
)

# Inspect refund cost-related columns
print("\nREFUND RECORDS - COST-RELATED COLUMNS:")
print(
    refunds_clean[
        ["order_id", "gmv", "discount", "delivery_fee"]
    ].head(10)
)

# Inspect delivered order cost-related columns
print("\nDELIVERED ORDER COST-RELATED COLUMNS:")
print(
    analysis_orders[
        ["order_id", "gmv", "discount", "delivery_fee", "created_at"]
    ].head(10)
)

# 64. QUESTION 6 - CONTRIBUTION MARGIN

import json

print("\n64. QUESTION 6 - CONTRIBUTION MARGIN")
print("-" * 60)

# STEP 1: Load cost assumptions
with open("data/raw/cost_sheet.json", "r") as file:
    cost_sheet = json.load(file)

gross_margin = cost_sheet["gross_margin_on_goods"]
packaging_cost = cost_sheet["packaging_cost_per_order"]
night_store_cost = cost_sheet[
    "night_store_cost_per_store_per_night_inr"
]

# STEP 2: Calculate revenue from delivered orders
margin_orders = analysis_orders.copy()

margin_orders["order_hour"] = (
    margin_orders["created_at"].dt.hour
)

margin_orders = margin_orders.merge(
    rider_cost,
    left_on="order_hour",
    right_on="hour",
    how="left"
)

# Check that every order has a rider cost
print("\nOrders without rider cost:")
print(margin_orders["rider_cost_per_order"].isna().sum())

# Goods margin + delivery fee
margin_orders["net_revenue"] = (
    gross_margin *
    (margin_orders["gmv"] - margin_orders["discount"])
    + margin_orders["delivery_fee"]
)

# Rider and packaging costs
margin_orders["packaging_cost"] = packaging_cost

# STEP 3: Calculate refund impact
refunds_q6 = refunds_clean[
    refunds_clean["order_created_at_ist"] >= launch_date
].copy()

refunds_q6["time_period"] = "Day"

refunds_q6.loc[
    refunds_q6["order_created_at_ist"].dt.hour < 4,
    "time_period"
] = "Night"

# Refunds reduce goods margin
refunds_q6["refund_revenue_adjustment"] = (
    gross_margin * refunds_q6["gmv"]
)

refund_adjustment = (
    refunds_q6.groupby("time_period")
    ["refund_revenue_adjustment"]
    .sum()
)

# STEP 4: Calculate number of calendar nights
first_night = analysis_orders["created_at"].min().normalize()
last_night = analysis_orders["created_at"].max().normalize()

number_of_nights = len(
    pd.date_range(
        start=first_night,
        end=last_night,
        freq="D"
    )
)

# STEP 5: Calculate total night-store fixed cost
total_night_stores = night_enabled_stores[
    "store_id"
].nunique()

total_night_store_cost = (
    total_night_stores *
    number_of_nights *
    night_store_cost
)

print("\nNIGHT STORE COST VALIDATION:")
print("Number of nights:", number_of_nights)
print("Night-enabled stores:", total_night_stores)
print("Total night-store cost: Rs.", total_night_store_cost)

# STEP 6: Calculate contribution margin by time period
period_summary = (
    margin_orders.groupby("time_period")
    .agg(
        total_orders=("order_id", "nunique"),
        goods_and_delivery_revenue=("net_revenue", "sum"),
        rider_cost=("rider_cost_per_order", "sum"),
        packaging_cost=("packaging_cost", "sum")
    )
)

# Add refund adjustment
period_summary["refund_adjustment"] = (
    refund_adjustment
)

period_summary["refund_adjustment"] = (
    period_summary["refund_adjustment"].fillna(0)
)

period_summary["total_net_revenue"] = (
    period_summary["goods_and_delivery_revenue"]
    + period_summary["refund_adjustment"]
)

# Store cost applies only to night
period_summary["night_store_cost"] = 0.0

period_summary.loc[
    "Night", "night_store_cost"
] = total_night_store_cost

period_summary["contribution_margin"] = (
    period_summary["total_net_revenue"]
    - period_summary["rider_cost"]
    - period_summary["packaging_cost"]
    - period_summary["night_store_cost"]
)

period_summary["contribution_margin_per_order"] = (
    period_summary["contribution_margin"]
    / period_summary["total_orders"]
)

print("\nCONTRIBUTION MARGIN - NIGHT VS DAY:")
print(period_summary.round(2).to_string())


# 65. QUESTION 7 - CITY WITH MOST NEGATIVE NIGHT MARGIN

print("\n65. QUESTION 7 - CITY CONTRIBUTION MARGIN")
print("-" * 60)

# Calculate revenue and variable costs by city
city_summary = (
    margin_orders[margin_orders["time_period"] == "Night"]
    .groupby("city")
    .agg(
        night_orders=("order_id", "nunique"),
        goods_and_delivery_revenue=("net_revenue", "sum"),
        rider_cost=("rider_cost_per_order", "sum"),
        packaging_cost=("packaging_cost", "sum")
    )
)

# Refund adjustment by original order city
city_refund_adjustment = (
    refunds_q6[refunds_q6["time_period"] == "Night"]
    .groupby("order_city")["refund_revenue_adjustment"]
    .sum()
)

city_summary["refund_adjustment"] = (
    city_refund_adjustment
)

city_summary["refund_adjustment"] = (
    city_summary["refund_adjustment"].fillna(0)
)

# Calculate fixed night-store cost for each city
stores_per_city = (
    night_enabled_stores.groupby("city")["store_id"]
    .nunique()
)

city_summary["night_store_cost"] = (
    stores_per_city *
    number_of_nights *
    night_store_cost
)

city_summary["night_store_cost"] = (
    city_summary["night_store_cost"].fillna(0)
)

# Calculate total contribution margin
city_summary["total_net_revenue"] = (
    city_summary["goods_and_delivery_revenue"]
    + city_summary["refund_adjustment"]
)

city_summary["contribution_margin"] = (
    city_summary["total_net_revenue"]
    - city_summary["rider_cost"]
    - city_summary["packaging_cost"]
    - city_summary["night_store_cost"]
)

city_summary["contribution_margin_per_order"] = (
    city_summary["contribution_margin"]
    / city_summary["night_orders"]
)

city_summary = city_summary.sort_values(
    "contribution_margin_per_order"
)

print("\nCITY-WISE NIGHT CONTRIBUTION MARGIN:")
print(city_summary.round(2).to_string())

print("\nCITY WITH MOST NEGATIVE NIGHT CONTRIBUTION MARGIN:")
print(city_summary["contribution_margin_per_order"].idxmin())

# 66. EXPERIMENT ANALYSIS - CUSTOMER BEHAVIOUR

from scipy import stats
import numpy as np

print("\n66. EXPERIMENT ANALYSIS - CUSTOMER BEHAVIOUR")
print("-" * 60)

# STEP 1: Create customer-level experiment dataset

experiment_customer_data = experiment_assignment.merge(
    night_orders_per_customer,
    on="customer_id",
    how="left"
)

experiment_customer_data["night_orders"] = (
    experiment_customer_data["night_orders"].fillna(0)
)

# STEP 2: Calculate customer conversion

experiment_customer_data["converted"] = (
    experiment_customer_data["night_orders"] >= 1
)

# STEP 3: Summarize each experiment group

experiment_behavior = (
    experiment_customer_data.groupby("experiment_group")
    .agg(
        assigned_users=("customer_id", "nunique"),
        customers_ordered=("converted", "sum"),
        total_night_orders=("night_orders", "sum")
    )
)

experiment_behavior["conversion_rate"] = (
    experiment_behavior["customers_ordered"]
    / experiment_behavior["assigned_users"] * 100
)

experiment_behavior["orders_per_assigned_user"] = (
    experiment_behavior["total_night_orders"]
    / experiment_behavior["assigned_users"]
)

experiment_behavior["orders_per_converted_user"] = (
    experiment_behavior["total_night_orders"]
    / experiment_behavior["customers_ordered"]
)

print("\nCUSTOMER BEHAVIOUR BY GROUP:")
print(experiment_behavior.round(4).to_string())


# STEP 4: Calculate order-level AOV

experiment_order_data = night_orders.merge(
    experiment_assignment[
        ["customer_id", "experiment_group"]
    ],
    on="customer_id",
    how="inner"
)

aov_summary = (
    experiment_order_data.groupby("experiment_group")
    .agg(
        night_orders=("order_id", "nunique"),
        total_gmv=("gmv", "sum")
    )
)

aov_summary["AOV"] = (
    aov_summary["total_gmv"] / aov_summary["night_orders"]
)

print("\nAVERAGE ORDER VALUE BY GROUP:")
print(aov_summary.round(2).to_string())


# STEP 5: Statistical significance of order frequency

control_values = experiment_customer_data.loc[
    experiment_customer_data["experiment_group"] == "control",
    "night_orders"
].to_numpy()

free_values = experiment_customer_data.loc[
    experiment_customer_data["experiment_group"] == "free_delivery",
    "night_orders"
].to_numpy()

welch_test = stats.ttest_ind(
    free_values,
    control_values,
    equal_var=False
)

print("\nWELCH T-TEST:")
print("T-statistic:", round(welch_test.statistic, 4))
print("P-value:", round(welch_test.pvalue, 6))


# STEP 6: Confidence interval for difference in order frequency

free_mean = np.mean(free_values)
control_mean = np.mean(control_values)

free_variance = np.var(free_values, ddof=1)
control_variance = np.var(control_values, ddof=1)

standard_error = np.sqrt(
    free_variance / len(free_values)
    + control_variance / len(control_values)
)

difference = free_mean - control_mean

degrees_freedom = (
    (free_variance / len(free_values)
     + control_variance / len(control_values)) ** 2
    /
    (
        (free_variance / len(free_values)) ** 2
        / (len(free_values) - 1)
        +
        (control_variance / len(control_values)) ** 2
        / (len(control_values) - 1)
    )
)

critical_value = stats.t.ppf(
    0.975,
    degrees_freedom
)

lower_bound = difference - critical_value * standard_error
upper_bound = difference + critical_value * standard_error

print("\n95% CONFIDENCE INTERVAL:")
print("Difference:", round(difference, 4))
print("Lower bound:", round(lower_bound, 4))
print("Upper bound:", round(upper_bound, 4))


# STEP 7: Interpret statistical significance

print("\nSTATISTICAL CONCLUSION:")

if welch_test.pvalue < 0.05:
    print("The difference is statistically significant.")
else:
    print("The difference is NOT statistically significant.")

print("\nSECTION 66 COMPLETED.")

# 67. CONVERSION RATE SIGNIFICANCE TEST

from scipy.stats import norm

print("\n67. CONVERSION RATE SIGNIFICANCE TEST")
print("-" * 55)

# Get customer counts
control_n = int(
    experiment_behavior.loc["control", "assigned_users"]
)

free_n = int(
    experiment_behavior.loc["free_delivery", "assigned_users"]
)

control_converted = int(
    experiment_behavior.loc["control", "customers_ordered"]
)

free_converted = int(
    experiment_behavior.loc["free_delivery", "customers_ordered"]
)

# Calculate conversion proportions
p_control = control_converted / control_n
p_free = free_converted / free_n

# Difference in conversion
conversion_difference = p_free - p_control

# Pooled proportion for the two-proportion test
pooled_p = (
    control_converted + free_converted
) / (control_n + free_n)

# Standard error under the null hypothesis
pooled_se = np.sqrt(
    pooled_p * (1 - pooled_p)
    * (1 / control_n + 1 / free_n)
)

# Z-statistic and two-sided p-value
z_stat = conversion_difference / pooled_se

p_value = 2 * norm.sf(abs(z_stat))

# 95% confidence interval for conversion difference
unpooled_se = np.sqrt(
    p_control * (1 - p_control) / control_n
    + p_free * (1 - p_free) / free_n
)

lower = conversion_difference - 1.96 * unpooled_se
upper = conversion_difference + 1.96 * unpooled_se

print("Control conversion:", round(p_control * 100, 4), "%")
print("Free delivery conversion:", round(p_free * 100, 4), "%")

print(
    "Conversion difference:",
    round(conversion_difference * 100, 4),
    "percentage points"
)

print("Z-statistic:", round(z_stat, 4))
print("P-value:", f"{p_value:.6f}")

print(
    "95% confidence interval:",
    round(lower * 100, 4),
    "to",
    round(upper * 100, 4),
    "percentage points"
)

if p_value < 0.05:
    print("Conversion difference is statistically significant.")
else:
    print("Conversion difference is NOT statistically significant.")

print("\nCHECKING REFUND DATA COLUMNS")
print("-" * 50)

print("\nrefunds_q6 columns:")
print(refunds_q6.columns.tolist())

print("\nrefunds_clean columns:")
print(refunds_clean.columns.tolist())

print("\nrefunds_q6 sample:")
print(refunds_q6.head())

print("\nrefunds_clean sample:")
print(refunds_clean.head())



# 68. EXPERIMENT - PROFITABILITY COMPARISON

print("\n68. EXPERIMENT - PROFITABILITY COMPARISON")
print("-" * 60)

# STEP 1: Keep only night orders
night_margin_orders = margin_orders[
    margin_orders["time_period"] == "Night"
].copy()

# STEP 2: Attach experiment group to night orders
experiment_margin = night_margin_orders.merge(
    experiment_assignment[
        ["customer_id", "experiment_group"]
    ],
    on="customer_id",
    how="inner",
    validate="many_to_one"
)

# STEP 3: Calculate financial metrics by experiment group
group_financials = (
    experiment_margin.groupby("experiment_group")
    .agg(
        night_orders=("order_id", "nunique"),
        total_gmv=("gmv", "sum"),
        total_discount=("discount", "sum"),
        delivery_fee_collected=("delivery_fee", "sum"),
        average_delivery_fee=("delivery_fee", "mean"),
        rider_cost=("rider_cost_per_order", "sum"),
        packaging_cost=("packaging_cost", "sum"),
        goods_and_delivery_revenue=("net_revenue", "sum")
    )
)

# STEP 4: Calculate zero-delivery-fee orders
zero_fee_orders = (
    experiment_margin.assign(
        zero_fee=experiment_margin["delivery_fee"] == 0
    )
    .groupby("experiment_group")["zero_fee"]
    .sum()
)

group_financials["zero_delivery_fee_orders"] = zero_fee_orders

group_financials["zero_fee_order_percentage"] = (
    group_financials["zero_delivery_fee_orders"]
    / group_financials["night_orders"] * 100
)

# STEP 5: Keep only night refunds
night_refunds_q6 = refunds_q6[
    refunds_q6["time_period"] == "Night"
].copy()

# customer_id_y is the customer ID of the original delivered order
night_refunds_q6 = night_refunds_q6.rename(
    columns={"customer_id_y": "original_customer_id"}
)

# Attach the original customer's experiment group
experiment_refunds = night_refunds_q6.merge(
    experiment_assignment[
        ["customer_id", "experiment_group"]
    ],
    left_on="original_customer_id",
    right_on="customer_id",
    how="inner",
    validate="many_to_one"
)

# STEP 6: Calculate refund adjustment by experiment group
refund_by_group = (
    experiment_refunds.groupby("experiment_group")
    ["refund_revenue_adjustment"]
    .sum()
)

group_financials["refund_adjustment"] = (
    refund_by_group.reindex(group_financials.index).fillna(0)
)

# STEP 7: Calculate variable contribution
group_financials["net_revenue_after_refunds"] = (
    group_financials["goods_and_delivery_revenue"]
    + group_financials["refund_adjustment"]
)

group_financials["variable_contribution"] = (
    group_financials["net_revenue_after_refunds"]
    - group_financials["rider_cost"]
    - group_financials["packaging_cost"]
)

group_financials["variable_contribution_per_order"] = (
    group_financials["variable_contribution"]
    / group_financials["night_orders"]
)

# STEP 8: Allocate shared night-store costs by order share
total_experiment_orders = group_financials["night_orders"].sum()

group_financials["allocated_store_cost"] = (
    group_financials["night_orders"]
    / total_experiment_orders
    * total_night_store_cost
)

group_financials["contribution_after_store_cost"] = (
    group_financials["variable_contribution"]
    - group_financials["allocated_store_cost"]
)

group_financials["contribution_per_order_after_store_cost"] = (
    group_financials["contribution_after_store_cost"]
    / group_financials["night_orders"]
)

# STEP 9: Display results
print("\nNIGHT ORDER VALIDATION:")
print("Night orders in analysis:", len(night_margin_orders))
print("Night orders assigned to experiment:", experiment_margin["order_id"].nunique())

print("\nNIGHT REFUND VALIDATION:")
print("Night refund records:", len(night_refunds_q6))
print("Night refunds linked to experiment groups:", len(experiment_refunds))

print("\nEXPERIMENT GROUP FINANCIAL RESULTS:")
print(group_financials.round(2).to_string())

print("\nCOMPARISON:")
print(
    "Variable contribution difference per order:",
    round(
        group_financials.loc[
            "free_delivery", "variable_contribution_per_order"
        ]
        - group_financials.loc[
            "control", "variable_contribution_per_order"
        ],
        2
    )
)

print("\nSECTION 68 COMPLETED.")


# 69. WEEKLY EXPERIMENT PERFORMANCE - NOVELTY EFFECT

print("\n69. WEEKLY EXPERIMENT PERFORMANCE")
print("-" * 60)

# STEP 1: Attach experiment groups to night orders
weekly_experiment = night_orders.merge(
    experiment_assignment[
        ["customer_id", "experiment_group"]
    ],
    on="customer_id",
    how="inner",
    validate="many_to_one"
).copy()

# STEP 2: Extract the week of each order
weekly_experiment["week"] = (
    weekly_experiment["created_at"]
    .dt.to_period("W")
    .astype(str)
)

# STEP 3: Count weekly orders by group
weekly_orders = (
    weekly_experiment.groupby(
        ["week", "experiment_group"]
    )
    .agg(
        night_orders=("order_id", "nunique"),
        customers_ordered=("customer_id", "nunique")
    )
    .reset_index()
)

print("\nWEEKLY NIGHT ORDER COUNTS:")
print(weekly_orders.to_string(index=False))

# STEP 4: Calculate weekly orders per assigned user
weekly_performance = weekly_orders.pivot(
    index="week",
    columns="experiment_group",
    values="night_orders"
).fillna(0)

weekly_performance["control_orders_per_assigned_user"] = (
    weekly_performance["control"] / 20902
)

weekly_performance["free_delivery_orders_per_assigned_user"] = (
    weekly_performance["free_delivery"] / 21098
)

weekly_performance["lift_percentage"] = (
    (
        weekly_performance["free_delivery_orders_per_assigned_user"]
        / weekly_performance["control_orders_per_assigned_user"]
    ) - 1
) * 100

print("\nWEEKLY EXPERIMENT PERFORMANCE:")
print(weekly_performance.round(4).to_string())

print("\nSECTION 69 COMPLETED.")


# 70. WEEKLY EXPERIMENT - STATISTICAL SIGNIFICANCE

from scipy import stats
import numpy as np

print("\n70. WEEKLY EXPERIMENT STATISTICAL TEST")
print("-" * 60)

# STEP 1: Prepare weekly night orders
weekly_test_data = night_orders.copy()

weekly_test_data["week"] = (
    weekly_test_data["created_at"]
    .dt.tz_localize(None)
    .dt.to_period("W")
    .astype(str)
)

# STEP 2: Attach experiment groups
weekly_test_data = weekly_test_data.merge(
    experiment_assignment[
        ["customer_id", "experiment_group"]
    ],
    on="customer_id",
    how="inner",
    validate="many_to_one"
)

# STEP 3: Count orders per customer per week
customer_week_orders = (
    weekly_test_data.groupby(
        ["customer_id", "experiment_group", "week"]
    )
    .agg(
        night_orders=("order_id", "nunique")
    )
    .reset_index()
)

# STEP 4: Create all customer-week combinations
# This ensures customers with zero orders are included.

all_weeks = sorted(weekly_test_data["week"].unique())

all_customer_weeks = pd.MultiIndex.from_product(
    [
        experiment_assignment["customer_id"],
        all_weeks
    ],
    names=["customer_id", "week"]
).to_frame(index=False)

all_customer_weeks = all_customer_weeks.merge(
    experiment_assignment[
        ["customer_id", "experiment_group"]
    ],
    on="customer_id",
    how="left",
    validate="many_to_one"
)

# STEP 5: Attach weekly order counts
customer_week_data = all_customer_weeks.merge(
    customer_week_orders,
    on=["customer_id", "experiment_group", "week"],
    how="left",
    validate="one_to_one"
)

customer_week_data["night_orders"] = (
    customer_week_data["night_orders"].fillna(0)
)

# STEP 6: Perform Welch's t-test for every week
weekly_statistical_results = []

for week in all_weeks:

    week_data = customer_week_data[
        customer_week_data["week"] == week
    ]

    control = week_data.loc[
        week_data["experiment_group"] == "control",
        "night_orders"
    ]

    free_delivery = week_data.loc[
        week_data["experiment_group"] == "free_delivery",
        "night_orders"
    ]

    control_mean = control.mean()
    free_mean = free_delivery.mean()

    difference = free_mean - control_mean

    # Welch's independent samples t-test
    test_result = stats.ttest_ind(
        free_delivery,
        control,
        equal_var=False
    )

    # Standard error for the difference
    se = np.sqrt(
        free_delivery.var(ddof=1) / len(free_delivery)
        + control.var(ddof=1) / len(control)
    )

    # Welch-Satterthwaite degrees of freedom
    a = free_delivery.var(ddof=1) / len(free_delivery)
    b = control.var(ddof=1) / len(control)

    degrees_freedom = (
        (a + b) ** 2
        /
        (
            (a ** 2 / (len(free_delivery) - 1))
            +
            (b ** 2 / (len(control) - 1))
        )
    )

    critical_value = stats.t.ppf(
        0.975,
        degrees_freedom
    )

    lower_bound = difference - critical_value * se
    upper_bound = difference + critical_value * se

    lift = (
        (free_mean / control_mean) - 1
    ) * 100 if control_mean > 0 else np.nan

    weekly_statistical_results.append({
        "week": week,
        "control_orders_per_user": control_mean,
        "free_orders_per_user": free_mean,
        "difference": difference,
        "lift_percentage": lift,
        "confidence_interval_lower": lower_bound,
        "confidence_interval_upper": upper_bound,
        "p_value": test_result.pvalue
    })

# STEP 7: Display results
weekly_significance = pd.DataFrame(
    weekly_statistical_results
)

weekly_significance["significant_at_5_percent"] = (
    weekly_significance["p_value"] < 0.05
)

print("\nWEEKLY STATISTICAL RESULTS:")
print(weekly_significance.round(5).to_string(index=False))

print("\nSECTION 70 COMPLETED.")


# 70. WEEKLY EXPERIMENT - STATISTICAL SIGNIFICANCE

from scipy import stats
import numpy as np

print("\n70. WEEKLY EXPERIMENT STATISTICAL TEST")
print("-" * 60)

# STEP 1: Prepare weekly night orders
weekly_test_data = night_orders.copy()

weekly_test_data["week"] = (
    weekly_test_data["created_at"]
    .dt.tz_localize(None)
    .dt.to_period("W")
    .astype(str)
)

# STEP 2: Attach experiment groups
weekly_test_data = weekly_test_data.merge(
    experiment_assignment[
        ["customer_id", "experiment_group"]
    ],
    on="customer_id",
    how="inner",
    validate="many_to_one"
)

# STEP 3: Count orders per customer per week
customer_week_orders = (
    weekly_test_data.groupby(
        ["customer_id", "experiment_group", "week"]
    )
    .agg(
        night_orders=("order_id", "nunique")
    )
    .reset_index()
)

# STEP 4: Create all customer-week combinations
# This ensures customers with zero orders are included.

all_weeks = sorted(weekly_test_data["week"].unique())

all_customer_weeks = pd.MultiIndex.from_product(
    [
        experiment_assignment["customer_id"],
        all_weeks
    ],
    names=["customer_id", "week"]
).to_frame(index=False)

all_customer_weeks = all_customer_weeks.merge(
    experiment_assignment[
        ["customer_id", "experiment_group"]
    ],
    on="customer_id",
    how="left",
    validate="many_to_one"
)

# STEP 5: Attach weekly order counts
customer_week_data = all_customer_weeks.merge(
    customer_week_orders,
    on=["customer_id", "experiment_group", "week"],
    how="left",
    validate="one_to_one"
)

customer_week_data["night_orders"] = (
    customer_week_data["night_orders"].fillna(0)
)

# STEP 6: Perform Welch's t-test for every week
weekly_statistical_results = []

for week in all_weeks:

    week_data = customer_week_data[
        customer_week_data["week"] == week
    ]

    control = week_data.loc[
        week_data["experiment_group"] == "control",
        "night_orders"
    ]

    free_delivery = week_data.loc[
        week_data["experiment_group"] == "free_delivery",
        "night_orders"
    ]

    control_mean = control.mean()
    free_mean = free_delivery.mean()

    difference = free_mean - control_mean

    # Welch's independent samples t-test
    test_result = stats.ttest_ind(
        free_delivery,
        control,
        equal_var=False
    )

    # Standard error for the difference
    se = np.sqrt(
        free_delivery.var(ddof=1) / len(free_delivery)
        + control.var(ddof=1) / len(control)
    )

    # Welch-Satterthwaite degrees of freedom
    a = free_delivery.var(ddof=1) / len(free_delivery)
    b = control.var(ddof=1) / len(control)

    degrees_freedom = (
        (a + b) ** 2
        /
        (
            (a ** 2 / (len(free_delivery) - 1))
            +
            (b ** 2 / (len(control) - 1))
        )
    )

    critical_value = stats.t.ppf(
        0.975,
        degrees_freedom
    )

    lower_bound = difference - critical_value * se
    upper_bound = difference + critical_value * se

    lift = (
        (free_mean / control_mean) - 1
    ) * 100 if control_mean > 0 else np.nan

    weekly_statistical_results.append({
        "week": week,
        "control_orders_per_user": control_mean,
        "free_orders_per_user": free_mean,
        "difference": difference,
        "lift_percentage": lift,
        "confidence_interval_lower": lower_bound,
        "confidence_interval_upper": upper_bound,
        "p_value": test_result.pvalue
    })

# STEP 7: Display results
weekly_significance = pd.DataFrame(
    weekly_statistical_results
)

weekly_significance["significant_at_5_percent"] = (
    weekly_significance["p_value"] < 0.05
)

print("\nWEEKLY STATISTICAL RESULTS:")
print(weekly_significance.round(5).to_string(index=False))

print("\nSECTION 70 COMPLETED.")

# 70. WEEKLY EXPERIMENT - STATISTICAL SIGNIFICANCE

from scipy import stats
import numpy as np

print("\n70. WEEKLY EXPERIMENT STATISTICAL TEST")
print("-" * 60)

# STEP 1: Prepare weekly night orders
weekly_test_data = night_orders.copy()

weekly_test_data["week"] = (
    weekly_test_data["created_at"]
    .dt.tz_localize(None)
    .dt.to_period("W")
    .astype(str)
)

# STEP 2: Attach experiment groups
weekly_test_data = weekly_test_data.merge(
    experiment_assignment[
        ["customer_id", "experiment_group"]
    ],
    on="customer_id",
    how="inner",
    validate="many_to_one"
)

# STEP 3: Count orders per customer per week
customer_week_orders = (
    weekly_test_data.groupby(
        ["customer_id", "experiment_group", "week"]
    )
    .agg(
        night_orders=("order_id", "nunique")
    )
    .reset_index()
)

# STEP 4: Create all customer-week combinations
# This ensures customers with zero orders are included.

all_weeks = sorted(weekly_test_data["week"].unique())

all_customer_weeks = pd.MultiIndex.from_product(
    [
        experiment_assignment["customer_id"],
        all_weeks
    ],
    names=["customer_id", "week"]
).to_frame(index=False)

all_customer_weeks = all_customer_weeks.merge(
    experiment_assignment[
        ["customer_id", "experiment_group"]
    ],
    on="customer_id",
    how="left",
    validate="many_to_one"
)

# STEP 5: Attach weekly order counts
customer_week_data = all_customer_weeks.merge(
    customer_week_orders,
    on=["customer_id", "experiment_group", "week"],
    how="left",
    validate="one_to_one"
)

customer_week_data["night_orders"] = (
    customer_week_data["night_orders"].fillna(0)
)

# STEP 6: Perform Welch's t-test for every week
weekly_statistical_results = []

for week in all_weeks:

    week_data = customer_week_data[
        customer_week_data["week"] == week
    ]

    control = week_data.loc[
        week_data["experiment_group"] == "control",
        "night_orders"
    ]

    free_delivery = week_data.loc[
        week_data["experiment_group"] == "free_delivery",
        "night_orders"
    ]

    control_mean = control.mean()
    free_mean = free_delivery.mean()

    difference = free_mean - control_mean

    # Welch's independent samples t-test
    test_result = stats.ttest_ind(
        free_delivery,
        control,
        equal_var=False
    )

    # Standard error for the difference
    se = np.sqrt(
        free_delivery.var(ddof=1) / len(free_delivery)
        + control.var(ddof=1) / len(control)
    )

    # Welch-Satterthwaite degrees of freedom
    a = free_delivery.var(ddof=1) / len(free_delivery)
    b = control.var(ddof=1) / len(control)

    degrees_freedom = (
        (a + b) ** 2
        /
        (
            (a ** 2 / (len(free_delivery) - 1))
            +
            (b ** 2 / (len(control) - 1))
        )
    )

    critical_value = stats.t.ppf(
        0.975,
        degrees_freedom
    )

    lower_bound = difference - critical_value * se
    upper_bound = difference + critical_value * se

    lift = (
        (free_mean / control_mean) - 1
    ) * 100 if control_mean > 0 else np.nan

    weekly_statistical_results.append({
        "week": week,
        "control_orders_per_user": control_mean,
        "free_orders_per_user": free_mean,
        "difference": difference,
        "lift_percentage": lift,
        "confidence_interval_lower": lower_bound,
        "confidence_interval_upper": upper_bound,
        "p_value": test_result.pvalue
    })

# STEP 7: Display results
weekly_significance = pd.DataFrame(
    weekly_statistical_results
)

weekly_significance["significant_at_5_percent"] = (
    weekly_significance["p_value"] < 0.05
)

print("\nWEEKLY STATISTICAL RESULTS:")
print(weekly_significance.round(5).to_string(index=False))

print("\nSECTION 70 COMPLETED.")

# 70. WEEKLY EXPERIMENT - STATISTICAL SIGNIFICANCE

from scipy import stats
import numpy as np

print("\n70. WEEKLY EXPERIMENT STATISTICAL TEST")
print("-" * 60)

# STEP 1: Prepare weekly night orders
weekly_test_data = night_orders.copy()

weekly_test_data["week"] = (
    weekly_test_data["created_at"]
    .dt.tz_localize(None)
    .dt.to_period("W")
    .astype(str)
)

# STEP 2: Attach experiment groups
weekly_test_data = weekly_test_data.merge(
    experiment_assignment[
        ["customer_id", "experiment_group"]
    ],
    on="customer_id",
    how="inner",
    validate="many_to_one"
)

# STEP 3: Count orders per customer per week
customer_week_orders = (
    weekly_test_data.groupby(
        ["customer_id", "experiment_group", "week"]
    )
    .agg(
        night_orders=("order_id", "nunique")
    )
    .reset_index()
)

# STEP 4: Create all customer-week combinations
# This ensures customers with zero orders are included.

all_weeks = sorted(weekly_test_data["week"].unique())

all_customer_weeks = pd.MultiIndex.from_product(
    [
        experiment_assignment["customer_id"],
        all_weeks
    ],
    names=["customer_id", "week"]
).to_frame(index=False)

all_customer_weeks = all_customer_weeks.merge(
    experiment_assignment[
        ["customer_id", "experiment_group"]
    ],
    on="customer_id",
    how="left",
    validate="many_to_one"
)

# STEP 5: Attach weekly order counts
customer_week_data = all_customer_weeks.merge(
    customer_week_orders,
    on=["customer_id", "experiment_group", "week"],
    how="left",
    validate="one_to_one"
)

customer_week_data["night_orders"] = (
    customer_week_data["night_orders"].fillna(0)
)

# STEP 6: Perform Welch's t-test for every week
weekly_statistical_results = []

for week in all_weeks:

    week_data = customer_week_data[
        customer_week_data["week"] == week
    ]

    control = week_data.loc[
        week_data["experiment_group"] == "control",
        "night_orders"
    ]

    free_delivery = week_data.loc[
        week_data["experiment_group"] == "free_delivery",
        "night_orders"
    ]

    control_mean = control.mean()
    free_mean = free_delivery.mean()

    difference = free_mean - control_mean

    # Welch's independent samples t-test
    test_result = stats.ttest_ind(
        free_delivery,
        control,
        equal_var=False
    )

    # Standard error for the difference
    se = np.sqrt(
        free_delivery.var(ddof=1) / len(free_delivery)
        + control.var(ddof=1) / len(control)
    )

    # Welch-Satterthwaite degrees of freedom
    a = free_delivery.var(ddof=1) / len(free_delivery)
    b = control.var(ddof=1) / len(control)

    degrees_freedom = (
        (a + b) ** 2
        /
        (
            (a ** 2 / (len(free_delivery) - 1))
            +
            (b ** 2 / (len(control) - 1))
        )
    )

    critical_value = stats.t.ppf(
        0.975,
        degrees_freedom
    )

    lower_bound = difference - critical_value * se
    upper_bound = difference + critical_value * se

    lift = (
        (free_mean / control_mean) - 1
    ) * 100 if control_mean > 0 else np.nan

    weekly_statistical_results.append({
        "week": week,
        "control_orders_per_user": control_mean,
        "free_orders_per_user": free_mean,
        "difference": difference,
        "lift_percentage": lift,
        "confidence_interval_lower": lower_bound,
        "confidence_interval_upper": upper_bound,
        "p_value": test_result.pvalue
    })

# STEP 7: Display results
weekly_significance = pd.DataFrame(
    weekly_statistical_results
)

weekly_significance["significant_at_5_percent"] = (
    weekly_significance["p_value"] < 0.05
)

print("\nWEEKLY STATISTICAL RESULTS:")
print(weekly_significance.round(5).to_string(index=False))

print("\nSECTION 70 COMPLETED.")


# 71. HOLM CORRECTION FOR WEEKLY TESTS

print("\n71. HOLM MULTIPLE-TESTING CORRECTION")
print("-" * 60)

# STEP 1: Copy the weekly statistical results
holm_results = weekly_significance.copy()

# STEP 2: Sort p-values from smallest to largest
holm_results = holm_results.sort_values(
    "p_value"
).reset_index(drop=True)

# STEP 3: Apply Holm correction
number_of_tests = len(holm_results)

holm_results["holm_adjusted_p"] = (
    holm_results["p_value"]
    * (
        number_of_tests
        - np.arange(number_of_tests)
    )
)

# STEP 4: Ensure adjusted p-values are non-decreasing
holm_results["holm_adjusted_p"] = (
    holm_results["holm_adjusted_p"]
    .cummax()
    .clip(upper=1)
)

# STEP 5: Determine significance after correction
holm_results["significant_after_holm"] = (
    holm_results["holm_adjusted_p"] < 0.05
)

# STEP 6: Display results
print("\nHOLM-CORRECTED RESULTS:")

print(
    holm_results[
        [
            "week",
            "p_value",
            "holm_adjusted_p",
            "significant_after_holm"
        ]
    ].to_string(
        index=False,
        formatters={
            "p_value": lambda x: f"{x:.6g}",
            "holm_adjusted_p": lambda x: f"{x:.6g}"
        }
    )
)

print("\nSECTION 71 COMPLETED.")

# 72. EXPERIMENT ASSIGNMENT DATE CHECK

print("\n72. EXPERIMENT ASSIGNMENT DATE CHECK")
print("-" * 50)

print("\nAssignment sample:")
print(experiment_assignment.head())

print("\nAssignment data types:")
print(experiment_assignment.dtypes)

print("\nAssignment date range:")
print("Earliest:", experiment_assignment["assigned_at"].min())
print("Latest:", experiment_assignment["assigned_at"].max())

print("\nAssignment counts:")
print(experiment_assignment["experiment_group"].value_counts())



# 73. PRE-EXPERIMENT RANDOMIZATION CHECK

from scipy import stats
import numpy as np

print("\n73. PRE-EXPERIMENT RANDOMIZATION CHECK")
print("-" * 60)

experiment_start = pd.Timestamp(
    "2026-09-28 00:00:00",
    tz="Asia/Kolkata"
)

# Previous delivered orders: all hours, before experiment launch
pre_orders = orders_analysis[
    (orders_analysis["status"] == "DELIVERED") &
    (orders_analysis["created_at"] < experiment_start)
].copy()

# Customer-level previous activity
pre_activity = (
    pre_orders.groupby("customer_id")
    .agg(
        previous_orders=("order_id", "nunique"),
        previous_gmv=("gmv", "sum")
    )
    .reset_index()
)

# Include assigned customers with zero previous orders
baseline = experiment_assignment[
    ["customer_id", "experiment_group"]
].merge(
    pre_activity,
    on="customer_id",
    how="left",
    validate="one_to_one"
)

baseline["previous_orders"] = baseline["previous_orders"].fillna(0)
baseline["previous_gmv"] = baseline["previous_gmv"].fillna(0)
baseline["previously_active"] = baseline["previous_orders"] > 0

# Summary
summary = baseline.groupby("experiment_group").agg(
    assigned_users=("customer_id", "nunique"),
    active_customers=("previously_active", "sum"),
    previous_orders=("previous_orders", "sum"),
    average_orders_per_user=("previous_orders", "mean"),
    average_gmv_per_user=("previous_gmv", "mean")
)

summary["active_customer_percentage"] = (
    summary["active_customers"] / summary["assigned_users"] * 100
)

print("\nPRE-EXPERIMENT CUSTOMER ACTIVITY:")
print(summary.round(3).to_string())

# Compare previous order frequency
control = baseline.loc[
    baseline["experiment_group"] == "control",
    "previous_orders"
]

treatment = baseline.loc[
    baseline["experiment_group"] == "free_delivery",
    "previous_orders"
]

welch = stats.ttest_ind(treatment, control, equal_var=False)

print("\nPREVIOUS ORDER FREQUENCY TEST:")
print("Control average:", round(control.mean(), 4))
print("Free delivery average:", round(treatment.mean(), 4))
print("Difference:", round(treatment.mean() - control.mean(), 4))
print("P-value:", f"{welch.pvalue:.6g}")

# Compare previous active-customer percentages
control_active = int(
    baseline.loc[
        baseline["experiment_group"] == "control",
        "previously_active"
    ].sum()
)

treatment_active = int(
    baseline.loc[
        baseline["experiment_group"] == "free_delivery",
        "previously_active"
    ].sum()
)

control_n = len(control)
treatment_n = len(treatment)

p_control = control_active / control_n
p_treatment = treatment_active / treatment_n

pooled = (
    (control_active + treatment_active)
    / (control_n + treatment_n)
)

se = np.sqrt(
    pooled * (1 - pooled)
    * (1 / control_n + 1 / treatment_n)
)

if se > 0:
    z = (p_treatment - p_control) / se
    p_value = 2 * stats.norm.sf(abs(z))
else:
    z = np.nan
    p_value = np.nan

print("\nPREVIOUS CUSTOMER ACTIVITY TEST:")
print("Control active rate:", round(p_control * 100, 3), "%")
print("Free delivery active rate:", round(p_treatment * 100, 3), "%")
print("Difference:", round((p_treatment - p_control) * 100, 3), "percentage points")
print("Z-statistic:", round(z, 4))
print("P-value:", f"{p_value:.6g}")

print("\nSECTION 73 COMPLETED.")


# 74. PRE-EXPERIMENT GMV BALANCE CHECK

from scipy import stats
import numpy as np

print("\n74. PRE-EXPERIMENT GMV BALANCE CHECK")
print("-" * 60)

control_gmv = baseline.loc[
    baseline["experiment_group"] == "control",
    "previous_gmv"
]

treatment_gmv = baseline.loc[
    baseline["experiment_group"] == "free_delivery",
    "previous_gmv"
]

gmv_test = stats.ttest_ind(
    treatment_gmv,
    control_gmv,
    equal_var=False
)

difference = treatment_gmv.mean() - control_gmv.mean()

print("Control average previous GMV: ₹", round(control_gmv.mean(), 2))
print("Free delivery average previous GMV: ₹", round(treatment_gmv.mean(), 2))
print("Difference: ₹", round(difference, 2))
print("P-value:", f"{gmv_test.pvalue:.6g}")

print("\nSECTION 74 COMPLETED.")




# 75. FORMAL TREATMENT-BY-WEEK INTERACTION TEST
# Using NumPy and SciPy; no statsmodels required.

import numpy as np
import pandas as pd
from scipy import stats

print("\n75. TREATMENT-BY-WEEK INTERACTION TEST")
print("-" * 65)

# STEP 1: Select experiment-period delivered night orders
experiment_start = pd.Timestamp(
    "2026-09-28 00:00:00",
    tz="Asia/Kolkata"
)

experiment_orders = analysis_orders[
    (analysis_orders["time_period"] == "Night") &
    (analysis_orders["created_at"] >= experiment_start)
].copy()

# STEP 2: Assign experiment week
experiment_orders["week_number"] = (
    (experiment_orders["created_at"] - experiment_start)
    .dt.days // 7
) + 1

experiment_orders = experiment_orders[
    experiment_orders["week_number"].between(1, 8)
].copy()

experiment_orders["week_number"] = (
    experiment_orders["week_number"].astype(int)
)

# STEP 3: Count orders per customer per week
weekly_counts = (
    experiment_orders.groupby(
        ["customer_id", "week_number"]
    )
    .agg(night_orders=("order_id", "nunique"))
    .reset_index()
)

# STEP 4: Create all customer-week combinations
weeks = pd.DataFrame({
    "week_number": range(1, 9)
})

panel = experiment_assignment[
    ["customer_id", "experiment_group"]
].merge(
    weeks,
    how="cross"
)

panel = panel.merge(
    weekly_counts,
    on=["customer_id", "week_number"],
    how="left",
    validate="one_to_one"
)

panel["night_orders"] = (
    panel["night_orders"].fillna(0).astype(int)
)

panel["treatment"] = (
    panel["experiment_group"] == "free_delivery"
).astype(int)

panel = panel.sort_values(
    ["customer_id", "week_number"]
).reset_index(drop=True)

print("\nPANEL DATA CHECK:")
print("Customer-week records:", len(panel))
print("Expected records:", len(experiment_assignment) * 8)
print("Unique customers:", panel["customer_id"].nunique())
print("Total night orders:", panel["night_orders"].sum())

# STEP 5: Construct regression design matrix
# Week 1 is the reference week.
# Control is the reference group.

week = panel["week_number"].to_numpy()
treatment = panel["treatment"].to_numpy()
y = panel["night_orders"].to_numpy(dtype=float)

n = len(panel)
number_of_customers = panel["customer_id"].nunique()

X = np.zeros((n, 16), dtype=float)

# Intercept
X[:, 0] = 1

# Week 2 to Week 8 indicators
for w in range(2, 9):
    X[:, w - 1] = (week == w).astype(float)

# Treatment indicator
X[:, 8] = treatment

# Treatment-by-week interaction indicators
for w in range(2, 9):
    X[:, 7 + w] =  (
        (week == w) & (treatment == 1)
    ).astype(float)

# STEP 6: Estimate regression coefficients
xtx = X.T @ X
xty = X.T @ y

beta = np.linalg.solve(xtx, xty)

residuals = y - X @ beta

# STEP 7: Calculate customer-clustered standard errors
# Each customer contributes exactly eight observations.

X_grouped = X.reshape(number_of_customers, 8, 16)
residuals_grouped = residuals.reshape(number_of_customers, 8)

cluster_scores = np.einsum(
    "gwp,gw->gp",
    X_grouped,
    residuals_grouped
)

meat = cluster_scores.T @ cluster_scores
bread = np.linalg.inv(xtx)

covariance = bread @ meat @ bread

# Small-sample correction
correction = (
    number_of_customers / (number_of_customers - 1)
) * (
    (n - 1) / (n - X.shape[1])
)

covariance = covariance * correction

# STEP 8: Joint Wald test of all seven interaction terms
interaction_indices = list(range(9, 16))

interaction_coefficients = beta[interaction_indices]

interaction_covariance = covariance[
    np.ix_(interaction_indices, interaction_indices)
]

wald_statistic = (
    interaction_coefficients
    @ np.linalg.solve(
        interaction_covariance,
        interaction_coefficients
    )
)

degrees_of_freedom = len(interaction_indices)

p_value = stats.chi2.sf(
    wald_statistic,
    degrees_of_freedom
)

print("\nTREATMENT-BY-WEEK INTERACTION TEST:")
print("Wald statistic:", round(wald_statistic, 4))
print("Degrees of freedom:", degrees_of_freedom)
print("P-value:", f"{p_value:.8g}")

print("\nINTERACTION COEFFICIENTS:")
for i, coefficient in enumerate(
    interaction_coefficients,
    start=2
):
    print(
        f"Week {i} versus Week 1: "
        f"{coefficient:.6f}"
    )

if p_value < 0.05:
    print(
        "\nConclusion: The treatment effect changes "
        "significantly across experiment weeks."
    )
else:
    print(
        "\nConclusion: Insufficient evidence that the "
        "treatment effect changes across experiment weeks."
    )

print("\nSECTION 75 COMPLETED.")



# 76. CUSTOMER-LEVEL EXPERIMENT PROFITABILITY SIGNIFICANCE TEST

import numpy as np
import pandas as pd
from scipy import stats

print("\n76. CUSTOMER-LEVEL EXPERIMENT PROFITABILITY TEST")
print("-" * 70)

# ---------------------------------------------------------
# STEP 1: SELECT DELIVERED NIGHT ORDERS DURING EXPERIMENT
# ---------------------------------------------------------

launch_date = pd.Timestamp(
    "2026-09-28 00:00:00",
    tz="Asia/Kolkata"
)

night_profit_orders = analysis_orders[
    (analysis_orders["time_period"] == "Night") &
    (analysis_orders["created_at"] >= launch_date)
].copy()

print("\nSTEP 1: NIGHT ORDER DATA")
print("Night delivered orders:", len(night_profit_orders))
print(
    "Unique customers:",
    night_profit_orders["customer_id"].nunique()
)

# ---------------------------------------------------------
# STEP 2: CALCULATE RIDER COST
# ---------------------------------------------------------

rider_cost_data = pd.read_csv(
    "data/raw/cost_rider_by_hour.csv"
)

rider_cost_lookup = rider_cost_data.set_index(
    "hour"
)["rider_cost_per_order"]

night_profit_orders["hour"] = (
    night_profit_orders["created_at"].dt.hour
)

night_profit_orders["rider_cost"] = (
    night_profit_orders["hour"].map(rider_cost_lookup)
)

if night_profit_orders["rider_cost"].isna().any():
    raise ValueError(
        "Rider cost missing for one or more order hours."
    )

# ---------------------------------------------------------
# STEP 3: CALCULATE CONTRIBUTION PER DELIVERED ORDER
# ---------------------------------------------------------

# Goods margin = 22% of GMV after discount
# Add delivery fee collected
# Subtract rider and packaging costs

night_profit_orders["goods_and_delivery_revenue"] = (
    0.22 * (
        night_profit_orders["gmv"]
        - night_profit_orders["discount"]
    )
    + night_profit_orders["delivery_fee"]
)

night_profit_orders["variable_contribution"] = (
    night_profit_orders["goods_and_delivery_revenue"]
    - night_profit_orders["rider_cost"]
    - 7.0
)

print("\nSTEP 3: ORDER CONTRIBUTION")
print(
    "Total variable contribution before refunds: ₹",
    round(
        night_profit_orders["variable_contribution"].sum(),
        2
    )
)

# ---------------------------------------------------------
# STEP 4: AGGREGATE ORDER CONTRIBUTION BY CUSTOMER
# ---------------------------------------------------------

customer_order_contribution = (
    night_profit_orders.groupby("customer_id")
    ["variable_contribution"]
    .sum()
)

# ---------------------------------------------------------
# STEP 5: LINK REFUNDS TO ORIGINAL DELIVERED ORDERS
# ---------------------------------------------------------

# Select refund records from cleaned, non-test orders.
refund_rows = orders_analysis[
    orders_analysis["status"] == "REFUNDED"
].copy()

# Refund IDs end in -R.
# Remove that suffix to recover the original order ID.

refund_rows["original_order_id"] = (
    refund_rows["order_id"]
    .str.replace(r"-R$", "", regex=True)
)

# Keep only the original night orders in our experiment period.
original_night_orders = night_profit_orders[
    ["order_id", "customer_id"]
].rename(
    columns={
        "order_id": "original_order_id",
        "customer_id": "original_customer_id"
    }
)

# Link each refund to its original delivered order.
night_profit_refunds = refund_rows.merge(
    original_night_orders,
    on="original_order_id",
    how="inner",
    validate="many_to_one"
)

# Refund GMV is negative.
# Its goods-margin impact is therefore also negative.

night_profit_refunds["refund_adjustment"] = (
    0.22 * night_profit_refunds["gmv"]
)

print("\nSTEP 5: REFUND VALIDATION")
print("Total refund records in cleaned data:", len(refund_rows))
print("Night experiment refunds linked:", len(night_profit_refunds))
print(
    "Unlinked night experiment refunds:",
    len(refund_rows) - len(
        refund_rows.merge(
            original_night_orders,
            on="original_order_id",
            how="inner"
        )
    )
)

# Aggregate refund adjustments by original customer.
refund_customer_contribution = (
    night_profit_refunds.groupby("original_customer_id")
    ["refund_adjustment"]
    .sum()
)

print(
    "Total refund adjustment: ₹",
    round(
        night_profit_refunds["refund_adjustment"].sum(),
        2
    )
)

# ---------------------------------------------------------
# STEP 6: INCLUDE ALL ASSIGNED CUSTOMERS
# ---------------------------------------------------------

# This is important:
# Customers with zero night orders must remain in the analysis.

customer_profit = experiment_assignment[
    ["customer_id", "experiment_group"]
].copy()

customer_profit["order_contribution"] = (
    customer_profit["customer_id"]
    .map(customer_order_contribution)
    .fillna(0)
)

customer_profit["refund_adjustment"] = (
    customer_profit["customer_id"]
    .map(refund_customer_contribution)
    .fillna(0)
)

customer_profit["total_variable_contribution"] = (
    customer_profit["order_contribution"]
    + customer_profit["refund_adjustment"]
)

print("\nSTEP 6: CUSTOMER DATA VALIDATION")
print("Assigned customers:", len(customer_profit))
print("Unique assigned customers:", customer_profit["customer_id"].nunique())
print(
    "Customers with night orders:",
    (customer_profit["order_contribution"] != 0).sum()
)
print(
    "Customers with refund adjustments:",
    (customer_profit["refund_adjustment"] != 0).sum()
)

# ---------------------------------------------------------
# STEP 7: SUMMARIZE PROFITABILITY BY EXPERIMENT GROUP
# ---------------------------------------------------------

profit_summary = customer_profit.groupby(
    "experiment_group"
).agg(
    assigned_users=("customer_id", "nunique"),
    total_contribution=(
        "total_variable_contribution", "sum"
    ),
    average_contribution_per_user=(
        "total_variable_contribution", "mean"
    ),
    median_contribution_per_user=(
        "total_variable_contribution", "median"
    )
)

print("\nCUSTOMER-LEVEL PROFITABILITY:")
print(profit_summary.round(2).to_string())

# ---------------------------------------------------------
# STEP 8: WELCH'S T-TEST
# ---------------------------------------------------------

control_values = customer_profit.loc[
    customer_profit["experiment_group"] == "control",
    "total_variable_contribution"
].to_numpy()

treatment_values = customer_profit.loc[
    customer_profit["experiment_group"] == "free_delivery",
    "total_variable_contribution"
].to_numpy()

welch_profit_test = stats.ttest_ind(
    treatment_values,
    control_values,
    equal_var=False
)

difference = (
    treatment_values.mean()
    - control_values.mean()
)

print("\nWELCH'S T-TEST:")
print(
    "Control contribution per user: ₹",
    round(control_values.mean(), 2)
)
print(
    "Free delivery contribution per user: ₹",
    round(treatment_values.mean(), 2)
)
print(
    "Difference (free delivery - control): ₹",
    round(difference, 2)
)
print(
    "T-statistic:",
    round(welch_profit_test.statistic, 4)
)
print(
    "P-value:",
    f"{welch_profit_test.pvalue:.8g}"
)

# ---------------------------------------------------------
# STEP 9: CUSTOMER-LEVEL BOOTSTRAP CONFIDENCE INTERVAL
# ---------------------------------------------------------

# Resample customers separately within each experiment group.
# Do not resample individual orders.

rng = np.random.default_rng(42)

bootstrap_iterations = 3000

bootstrap_differences = np.empty(
    bootstrap_iterations
)

for i in range(bootstrap_iterations):

    control_sample = rng.choice(
        control_values,
        size=len(control_values),
        replace=True
    )

    treatment_sample = rng.choice(
        treatment_values,
        size=len(treatment_values),
        replace=True
    )

    bootstrap_differences[i] = (
        treatment_sample.mean()
        - control_sample.mean()
    )

ci_lower, ci_upper = np.percentile(
    bootstrap_differences,
    [2.5, 97.5]
)

print("\n95% BOOTSTRAP CONFIDENCE INTERVAL:")
print("Lower bound: ₹", round(ci_lower, 2))
print("Upper bound: ₹", round(ci_upper, 2))

# ---------------------------------------------------------
# STEP 10: FINAL INTERPRETATION
# ---------------------------------------------------------

print("\nFINAL PROFITABILITY INTERPRETATION:")

if (
    welch_profit_test.pvalue < 0.05
    and ci_upper < 0
):
    print(
        "Free delivery generated significantly lower "
        "variable contribution per assigned customer."
    )

elif (
    welch_profit_test.pvalue < 0.05
    and ci_lower > 0
):
    print(
        "Free delivery generated significantly higher "
        "variable contribution per assigned customer."
    )

else:
    print(
        "Insufficient evidence of a statistically significant "
        "difference in variable contribution per customer."
    )

print("\nSECTION 76 COMPLETED.")


# 77. BASELINE-ADJUSTED EXPERIMENT ANALYSIS

import numpy as np
import pandas as pd
from scipy import stats

print("\n77. BASELINE-ADJUSTED EXPERIMENT ANALYSIS")
print("-" * 65)

launch_date = pd.Timestamp(
    "2026-09-28 00:00:00",
    tz="Asia/Kolkata"
)

# STEP 1: Previous delivered orders before experiment
pre_orders = orders_analysis[
    (orders_analysis["status"] == "DELIVERED") &
    (orders_analysis["created_at"] < launch_date)
].copy()

pre_activity = (
    pre_orders.groupby("customer_id")
    .agg(
        previous_orders=("order_id", "nunique"),
        previous_gmv=("gmv", "sum")
    )
    .reset_index()
)

# STEP 2: Night orders during experiment
experiment_night_orders = analysis_orders[
    (analysis_orders["time_period"] == "Night") &
    (analysis_orders["created_at"] >= launch_date)
].copy()

experiment_activity = (
    experiment_night_orders.groupby("customer_id")
    .agg(
        experiment_night_orders=("order_id", "nunique")
    )
    .reset_index()
)

# STEP 3: Create one row per assigned customer
adjusted_data = experiment_assignment[
    ["customer_id", "experiment_group"]
].merge(
    pre_activity,
    on="customer_id",
    how="left",
    validate="one_to_one"
).merge(
    experiment_activity,
    on="customer_id",
    how="left",
    validate="one_to_one"
)

adjusted_data = adjusted_data.fillna({
    "previous_orders": 0,
    "previous_gmv": 0,
    "experiment_night_orders": 0
})

adjusted_data["treatment"] = (
    adjusted_data["experiment_group"] == "free_delivery"
).astype(int)

# Scale GMV to units of ₹1,000
adjusted_data["previous_gmv_1000"] = (
    adjusted_data["previous_gmv"] / 1000
)

# STEP 4: Build regression matrix
y = adjusted_data["experiment_night_orders"].to_numpy(
    dtype=float
)

X = np.column_stack([
    np.ones(len(adjusted_data)),
    adjusted_data["treatment"].to_numpy(),
    adjusted_data["previous_orders"].to_numpy(),
    adjusted_data["previous_gmv_1000"].to_numpy()
])

# STEP 5: Estimate adjusted treatment effect
xtx_inverse = np.linalg.inv(X.T @ X)

beta = xtx_inverse @ X.T @ y

residuals = y - X @ beta

# HC3 heteroskedasticity-robust standard errors
leverage = np.sum(
    (X @ xtx_inverse) * X,
    axis=1
)

adjusted_residuals = residuals / (1 - leverage)

meat = X.T @ (
    X * (adjusted_residuals ** 2)[:, None]
)

covariance = xtx_inverse @ meat @ xtx_inverse

standard_errors = np.sqrt(np.diag(covariance))

# Treatment coefficient is the second coefficient
treatment_effect = beta[1]
treatment_se = standard_errors[1]

degrees_freedom = len(y) - X.shape[1]

t_statistic = treatment_effect / treatment_se

p_value = 2 * stats.t.sf(
    abs(t_statistic),
    degrees_freedom
)

critical_value = stats.t.ppf(
    0.975,
    degrees_freedom
)

ci_lower = treatment_effect - critical_value * treatment_se
ci_upper = treatment_effect + critical_value * treatment_se

# STEP 6: Print results
print("\nCUSTOMER COUNT:", len(adjusted_data))

print("\nBASELINE-ADJUSTED TREATMENT EFFECT:")
print(
    "Adjusted additional night orders per customer:",
    round(treatment_effect, 5)
)
print("Standard error:", round(treatment_se, 5))
print("T-statistic:", round(t_statistic, 4))
print("P-value:", f"{p_value:.8g}")

print("\n95% CONFIDENCE INTERVAL:")
print("Lower bound:", round(ci_lower, 5))
print("Upper bound:", round(ci_upper, 5))

if p_value < 0.05:
    print(
        "\nConclusion: The adjusted treatment effect "
        "is statistically significant."
    )
else:
    print(
        "\nConclusion: The adjusted treatment effect "
        "is not statistically significant."
    )

print("\nSECTION 77 COMPLETED.")


# 78. EXPORT CLEANED DATA FOR DASHBOARD

from pathlib import Path

# Locate the main project folder
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Create processed folder if it does not exist
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# Export cleaned datasets
orders_analysis.to_csv(
    PROCESSED_DIR / "orders_analysis.csv",
    index=False
)

analysis_orders.to_csv(
    PROCESSED_DIR / "analysis_orders.csv",
    index=False
)

experiment_assignment.to_csv(
    PROCESSED_DIR / "experiment_assignment.csv",
    index=False
)

print("\nDashboard datasets exported successfully!")

print("Saved files:")
for file in PROCESSED_DIR.glob("*.csv"):
    print(file.name, "-", file.stat().st_size, "bytes")


# STREAMLIT RENDERING TEST

import streamlit as st

st.title("🌙 Zippto Night Owl")
st.header("Data Exploration Dashboard")

st.success("Streamlit is rendering inside the data exploration file!")

st.metric("Night Orders", "29,343")
st.metric("Night Order Share", "16.89%")