import qrcode
url = input("Enter your URL:")
filename = input("Enter the filename to save the content::")
if not filename.endswith(".png"):
  filename = filename + ".png"
image = qrcode.make(url)
image.save(filename)