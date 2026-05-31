from pathlib import Path


def generate_similarity_report(
    file_a_path,
    file_b_path,
    overlapping_ranges,
    output_file="similarity_report.txt"
):
    """
    Generate a human-readable report of similar code regions.
    """

    # Read both files
    with open(file_a_path, "r", encoding="utf-8") as f:
        file_a_lines = f.readlines()

    with open(file_b_path, "r", encoding="utf-8") as f:
        file_b_lines = f.readlines()

    with open(output_file, "w", encoding="utf-8") as report:

        report.write("=" * 70 + "\n")
        report.write("CODE SIMILARITY REPORT\n")
        report.write("=" * 70 + "\n\n")

        for idx, overlap in enumerate(overlapping_ranges, start=1):

            a_start_line = overlap["A_start_pos"][0]
            a_end_line = overlap["A_end_pos"][0]

            b_start_line = overlap["B_start_pos"][0]
            b_end_line = overlap["B_end_pos"][0]

            report.write("=" * 70 + "\n")
            report.write(f"SIMILAR REGION #{idx}\n")
            report.write("=" * 70 + "\n\n")

            # FILE A
            report.write(f"FILE A: {file_a_path}\n")
            report.write(f"Lines: {a_start_line + 1} - {a_end_line + 1}\n\n")

            for i in range(a_start_line, a_end_line + 1):
                report.write(f"{i+1:4d} | {file_a_lines[i]}")

            report.write("\n")

            report.write("-" * 70 + "\n\n")

            # FILE B
            report.write(f"FILE B: {file_b_path}\n")
            report.write(f"Lines: {b_start_line + 1} - {b_end_line + 1}\n\n")

            for i in range(b_start_line, b_end_line + 1):
                report.write(f"{i+1:4d} | {file_b_lines[i]}")

            report.write("\n\n")

    print(f"\nSimilarity report generated: {output_file}") 