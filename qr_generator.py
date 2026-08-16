import qrcode

print("=== QR Code Generator ===")

data = input("Enter the text or URL: ")

img = qrcode.make(data)

file_name = input("Enter file name (without .png): ")

img.save(file_name + ".png")

print("\nQR Code generated successfully!")
print(f"Saved as: {file_name}.png")