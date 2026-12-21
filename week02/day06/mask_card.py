# week02/day06/mask_card.py - Mask all but the last 4 digits of a card number

card = "4532-1198-4420-8871"
masked = f"****-****-****-{card[-4:]}"

assert masked == "****-****-****-8871"
print(masked)
