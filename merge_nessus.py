#!/usr/bin/env python3
import os
import sys
import xml.etree.ElementTree as ET

def merge_nessus_files(directory, output_file, report_name="Merged Report"):
    nessus_files = [f for f in os.listdir(directory) if f.endswith(".nessus")]
    
    if not nessus_files:
        print("❌ No .nessus files found in directory.")
        return

    print(f"📂 Found {len(nessus_files)} .nessus files.")

    # Load the first file as base
    base_tree = ET.parse(os.path.join(directory, nessus_files[0]))
    base_root = base_tree.getroot()

    report = base_root.find("Report")
    if report is None:
        print("❌ Could not find <Report> in base file.")
        return

    # Change the report name
    report.set("name", report_name)

    total_hosts = 0

    # Start merging from second file
    for filename in nessus_files[1:]:
        print(f"🔄 Merging from: {filename}")
        tree = ET.parse(os.path.join(directory, filename))
        root = tree.getroot()
        rep = root.find("Report")
        if rep is not None:
            for host in rep.findall("ReportHost"):
                report.append(host)
                total_hosts += 1

    output_path = os.path.join(directory, output_file)
    base_tree.write(output_path, encoding="utf-8", xml_declaration=True)

    print(f"✅ Merged {len(nessus_files)} files with {total_hosts} additional hosts.")
    print(f"📁 Output written to: {output_path}")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Merge multiple Nessus .nessus files.")
    parser.add_argument("directory", nargs="?", default=".", help="Directory containing .nessus files")
    parser.add_argument("-o", "--output", default="merged_report.nessus", help="Output file name")
    parser.add_argument("-n", "--name", default="Merged Report", help="Report name")
    args = parser.parse_args()

    merge_nessus_files(args.directory, args.output, args.name)
