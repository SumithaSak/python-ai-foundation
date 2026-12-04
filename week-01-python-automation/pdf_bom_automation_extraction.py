import pdfplumber
import pandas as pd
import re

pdf_path = r"C:\Users\SumithaSakthivel\OneDrive - Nutanix\Documents\Projects\2.BOM Automation\Dell_poweredge_16g\R660_16g.pdf"
data = []

# Step 1: Extract headings + page numbers from Table of Contents (assumed to be page 2)
with pdfplumber.open(pdf_path) as pdf:
    toc_page = pdf.pages[1]  # page 2 (index 1)
    toc_text = toc_page.extract_text()
    toc_lines = toc_text.split('\n')

    # Extract headings and corresponding page numbers
    heading_map = {}  # {heading: page_number}
    for line in toc_lines:
        match = re.match(r'^(.*?)\.{2,}\s+(\d+)$', line.strip())
        if match:
            heading = match.group(1).strip()
            page_num = int(match.group(2))
            heading_map[heading] = page_num

    print("Detected Headings with Page Numbers:")
    for h, p in heading_map.items():
        print(f"{h} => Page {p}")

    # Step 2: Extract content under each heading
    for heading, page_num in heading_map.items():
        # Page numbers in PDF libraries are 0-indexed
        page_index = page_num - 1

        # Handle out-of-range page references
        if page_index >= len(pdf.pages):
            continue

        page = pdf.pages[page_index]
        lines = page.extract_text().split('\n')

        current_model = None

        for line in lines:
            line = line.strip()

            # Detect model name (example: "Dell PowerEdge R660 16G Hardware Compatibility List")
            model_match = re.search(r'Dell\s+PowerEdge\s+(.+?)\s+Hardware Compatibility List', line, re.IGNORECASE)
            if model_match:
                current_model = "Dell PowerEdge " + model_match.group(1).strip()
                continue

            # Skip heading lines, notes, empty lines
            if not line or line == heading or line.lower().startswith("note:"):
                continue

            if current_model:
                data.append({
                    "Model": current_model,
                    "Spec_Type": heading,
                    "Specification": line
                })

# Step 3: Build DataFrame
df = pd.DataFrame(data)
print("\nExtracted Structured Data:")
print(df.head(20))

# Optional: Save to Excel
df.to_excel("extracted_model_specs.xlsx", index=False)
