
import os
import pyarrow.parquet as pq

ROOT = r"E:\MMCQA_Data"

for split in ["dev", "devtest"]:
    path = os.path.join(ROOT, "rows", f"qa_india_{split}_te.parquet")

    table = pq.read_table(path)
    rows = table.to_pylist()

    print(f"\n{'=' * 50}")
    print(f"TELUGU {split.upper()} DATASET")
    print(f"{'=' * 50}")

    print("Number of rows:", len(rows))
    print("Columns:", table.column_names)

    # Check image availability
    missing = [
        row["image"]
        for row in rows
        if not os.path.isfile(os.path.join(ROOT, row["image"]))
    ]

    print("Missing images:", len(missing))
    print("Audio column present:", "audio" in table.column_names)

    # Inspect three examples
    for row in rows[:3]:
        print("\nID:", row["id"])
        print("Image:", row["image"])
        print("Question:", row["question"])

        if "answer" in row:
            print("Answer:", row["answer"])
