import pikepdf
import os

input_file = "locked_test.pdf"
output_file = "locked_test_unlocked.pdf"

if os.path.exists(output_file):
    os.remove(output_file)

try:
    # Mimic the logic in main.py
    with pikepdf.open(input_file) as pdf:
        pdf.save(output_file)
    
    print(f"Successfully saved {output_file}")
    
    # Verify the output file has no encryption
    with pikepdf.open(output_file) as pdf:
        if not pdf.is_encrypted:
            print("Verification PASSED: Output file is not encrypted.")
        else:
            print("Verification FAILED: Output file is still encrypted.")
            exit(1)

except Exception as e:
    print(f"Verification FAILED with error: {e}")
    exit(1)
