offset0 = 0x4000      # slot0
offset1 = 0x73EFD8    # slot1
offset2 = 0xE79FAE    # slot2
offset3 = 0x15B4F84   # slot3

outpt = open("logo_lavender_by_BULLA.img", "wb")
outpt.write(bytearray(30343004))

outpt.seek(offset0)
outpt.write(open("slot0.bmp", "rb").read())

outpt.seek(offset1)
outpt.write(open("slot1.bmp", "rb").read())

outpt.seek(offset2)
outpt.write(open("slot2.bmp", "rb").read())

outpt.seek(offset3)
outpt.write(open("slot3.bmp", "rb").read())

outpt.close()
