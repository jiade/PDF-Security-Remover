import pikepdf

pdf = pikepdf.new()
page = pdf.add_blank_page(page_size=(595.28, 841.89)) # A4

# Add some text to make it valid content
# (pikepdf is low level, adding text is complex, but a blank page is a valid PDF)

# Save with OWNER password (permissions) but NO USER password (can open directly)
# allow=pikepdf.Permissions(none=True) disables everything (print, copy, etc)
pdf.save('locked_test.pdf', 
         encryption=pikepdf.Encryption(owner="owner123", user="", allow=pikepdf.Permissions(extract=False, print_lowres=False, print_highres=False, modify_assembly=False, modify_form=False, modify_annotation=False, modify_other=False)))

print("Created locked_test.pdf with restrictions.")
