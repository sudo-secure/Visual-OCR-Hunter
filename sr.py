import os
import sys
import argparse
from PIL import Image
import pytesseract
import re
from patterns import patterns

try:
    pytesseract.get_tesseract_version()
except pytesseract.TesseractNotFoundError:
    print("ERROR: Tesseract is not installed or not in PATH")
    print("Please install Tesseract from: https://github.com/UB-Mannheim/tesseract/wiki")
    sys.exit(1)

parser = argparse.ArgumentParser(description='OCR scanner for sensitive data detection')
parser.add_argument('folder', help='Path to folder with screenshots')
parser.add_argument('--lang', default='eng', help='Language for OCR (default: eng). Examples: eng, rus, eng+rus, etc.')
args = parser.parse_args()

folder = args.folder
language = args.lang

if not os.path.exists(folder):
    print(f"ERROR: Folder '{folder}' does not exist")
    sys.exit(1)

supported_formats = (".png", ".jpg", ".jpeg", ".bmp", ".tiff", ".tif", ".webp")

total_images = 0
processed_images = 0
failed_images = 0
total_matches = 0
matches_by_type = {key: 0 for key in patterns.keys()}

all_findings = []

print(f"\n📁 Scanning folder: {folder}")
print(f"🌐 OCR Language: {language}")
print("=" * 60)

# First, count total images
for filename in os.listdir(folder):
    if filename.lower().endswith(supported_formats):
        total_images += 1

print(f"📸 Total images found: {total_images}")
print("=" * 60)

for filename in os.listdir(folder):
    if filename.lower().endswith(supported_formats):
        path = os.path.join(folder, filename)
        
        try:
            img = Image.open(path)
            text = pytesseract.image_to_string(img, lang=language)
            
            print(f"\n✅ Processing: {filename}")
            
            findings = []
            for pattern_name, pattern_regex in patterns.items():
                matches = re.findall(pattern_regex, text)
                if matches:
                    count = len(matches)
                    matches_by_type[pattern_name] += count
                    total_matches += count
                    findings.append(f"  🔍 {pattern_name}: {count} match(es)")
                    for match in matches[:3]:  # Show first 3 matches
                        findings.append(f"     → {match[:100]}")
                    if len(matches) > 3:
                        findings.append(f"     ... and {len(matches) - 3} more")
            
            if findings:
                all_findings.append(f"\n--- {filename} ---")
                all_findings.extend(findings)
            else:
                all_findings.append(f"\n--- {filename} ---")
                all_findings.append("  No sensitive data found")
            
            processed_images += 1
            
        except Exception as e:
            print(f"\n❌ Failed: {filename} - {e}")
            failed_images += 1

with open("wow.txt", "w", encoding="utf-8") as f:
    f.write("=" * 80 + "\n")
    f.write("OCR SCAN RESULTS - SENSITIVE DATA DETECTION\n")
    f.write("=" * 80 + "\n\n")
    
    f.write("STATISTICS:\n")
    f.write("-" * 40 + "\n")
    f.write(f"Folder scanned:         {folder}\n")
    f.write(f"OCR Language:           {language}\n")
    f.write(f"Total images found:     {total_images}\n")
    f.write(f"Successfully processed: {processed_images}\n")
    f.write(f"Failed to process:      {failed_images}\n")
    f.write(f"Total matches found:    {total_matches}\n\n")
    
    f.write("BREAKDOWN BY TYPE:\n")
    f.write("-" * 40 + "\n")
    for pattern_name, count in sorted(matches_by_type.items(), key=lambda x: x[1], reverse=True):
        if count > 0:
            f.write(f"{pattern_name:20} : {count}\n")
    
    f.write("\n" + "=" * 80 + "\n")
    f.write("DETAILED FINDINGS:\n")
    f.write("=" * 80 + "\n")
    
    for line in all_findings:
        f.write(line + "\n")
    
    f.write("\n" + "=" * 80 + "\n")
    f.write(f"Scan completed at: {__import__('datetime').datetime.now()}\n")
    f.write("=" * 80 + "\n")

print("\n" + "=" * 60)
print("📊 FINAL STATISTICS")
print("=" * 60)
print(f"✅ Processed: {processed_images}/{total_images} images")
print(f"❌ Failed: {failed_images} images")
print(f"🔍 Total matches found: {total_matches}")
print(f"🌐 OCR Language used: {language}")
print("\n📈 Matches by type:")
for pattern_name, count in sorted(matches_by_type.items(), key=lambda x: x[1], reverse=True):
    if count > 0:
        print(f"   {pattern_name}: {count}")
print("\n💾 Results saved to: wow.txt")
print("=" * 60)