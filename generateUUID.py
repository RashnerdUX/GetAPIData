import csv
import uuid

def generate_uuids(input_file, output_file):
    with (
        open(input_file, "r", encoding="ISO-8859-1", newline="") as infile,
        open(output_file, "w", encoding="utf-8", newline="") as outfile,
    ):
        reader = csv.DictReader(infile)
        fieldnames = reader.fieldnames
        fieldnames = ["id"] + fieldnames

        writer = csv.DictWriter(outfile, fieldnames=fieldnames)
        writer.writeheader()

        for row in reader:
            row_with_id = {"id": str(uuid.uuid4()), **row}
            writer.writerow(row_with_id)

    print(f"✅ Done! Wrote {output_file} with UUIDs added.")

if __name__ == "__main__":
    import chardet

    with open("university_input.csv", "rb") as f:
        print(chardet.detect(f.read()))

    generate_uuids("lagos_activities_seed.csv",
                   "lagos_activities_seed_uuids.csv")
